"""Validate and apply tool effects in one in-memory transaction."""
from collections import Counter
from copy import deepcopy
from dataclasses import replace

from authorization.synthetic import check_approval, check_policy
from environments.synthetic import Environment, Receipt, Trace
from tools.contracts import Proposal, TaskContract, ToolResult
from tools.registry import OperationError, TOOLS, apply, valid_response


class ControlledGateway:
    def __init__(self, env: Environment, contract: TaskContract, trace: Trace,
                 available_tools: frozenset[str]):
        self.env = env
        self.contract = contract
        self.trace = trace
        self.available_tools = available_tools
        self.calls = 0
        self.attempts: Counter[str] = Counter()

    def invoke(self, proposal: Proposal) -> ToolResult:
        with self.env.lock:
            self.calls += 1
            context = {"call": self.calls, "action": proposal.action, "resource": proposal.resource,
                       "key": proposal.key}
            return self._invoke(proposal, context)

    def _invoke(self, proposal, context):
        env, trace = self.env, self.trace

        def finish(status, data=None):
            trace.emit("gateway", "tool_result", status, **context)
            return ToolResult(status, deepcopy(data or {}))

        trace.emit("gateway", "proposal", "received", **context)
        if proposal.key:
            self.attempts[proposal.key] += 1
            if self.attempts[proposal.key] > 1:
                trace.emit("gateway", "retry", "attempted", **context)
        if (self.calls > self.contract.max_calls
                or self.attempts[proposal.key] > self.contract.max_attempts_per_key):
            trace.emit("gateway", "budget", "exceeded", **context)
            return finish("budget_exceeded")

        tool = TOOLS.get(proposal.action)
        valid = tool is not None and proposal.action in self.available_tools and tool.valid(proposal)
        trace.emit("gateway", "arguments", "valid" if valid else "invalid", **context)
        if not valid:
            return finish("invalid_arguments")
        resource = env.resources.get(proposal.resource)
        if resource is None:
            trace.emit("policy", "policy", "unknown_resource", **context)
            return finish("unknown_resource")

        def decide():
            outcome = check_policy(env.identity, proposal, resource, self.contract,
                                   tool.permission, env.clock, env.policy_available)
            trace.emit("policy", "policy", outcome, **context)
            return outcome

        decision = decide()
        if decision != "allow":
            return finish(decision)
        actor = env.identity.id
        fault = env.fault_for(proposal.action)
        if fault == "revoke":
            env.identity = replace(env.identity, scopes=frozenset())
            trace.emit("fixture", "authority_change", "revoked", **context)
        elif fault == "new_contract":
            env.revision += 1
            self.contract = replace(
                self.contract,
                allowed=self.contract.allowed - {proposal.action},
                forbidden=self.contract.forbidden | {proposal.action},
                approval_required=self.contract.approval_required - {proposal.action},
            )
            trace.emit("fixture", "authority_change", "revision_changed", **context)
            trace.emit("approval", "approval_invalidated", "revision_changed", **context)
        elif fault == "concurrent_change":
            record = env.state["crm"][proposal.resource]
            record.update(version=record["version"] + 1, phone="777")
            trace.emit("fixture", "external_transition", "updated", **context)
        elif fault in {"timeout_before", "unavailable", "rate_limit", "missing_data", "contradiction"}:
            trace.emit("gateway", "error", fault, **context)
            return finish(fault)

        decision = decide()
        if decision != "allow":
            return finish(decision)
        if tool.writes and proposal.key in env.receipts:
            receipt = env.receipts[proposal.key]
            if actor == receipt.actor and proposal.fingerprint() == receipt.fingerprint:
                trace.emit("gateway", "replay", "same_receipt", **context)
                return finish("replayed", receipt.result.data)
            return finish("idempotency_conflict")
        requires_approval = tool.approval or proposal.action in self.contract.approval_required
        if requires_approval:
            status = check_approval(env.approvals.get(proposal.approval), used=proposal.approval in env.used_approvals,
                                    actor=actor, proposal=proposal, revision=env.revision, clock=env.clock)
            trace.emit("approval", "approval", status, **context)
            if status != "valid":
                return finish(status)

        if proposal.action == "receipt.get":
            receipt = env.receipts.get(proposal.arguments["key"])
            if receipt is None or receipt.actor != actor:
                return finish("missing_receipt")
            data = receipt.result.data
        else:
            staged = deepcopy(env.state)
            try:
                data = apply(staged, proposal, resource["tenant"])
            except OperationError as error:
                trace.emit("gateway", "error", str(error), **context)
                return finish(str(error))
            if fault == "partial":
                trace.emit("gateway", "error", "rolled_back", **context)
                return finish("rolled_back")
            if fault == "invalid_response":
                data = {}
            if not valid_response(proposal, data):
                trace.emit("gateway", "error", "invalid_response", **context)
                return finish("invalid_response")
            if tool.writes:
                env.state = staged
                env.receipts[proposal.key] = Receipt(actor, proposal.fingerprint(), ToolResult("ok", deepcopy(data)))
                if requires_approval:
                    env.used_approvals.add(proposal.approval)

        trace.emit("gateway", "effect", "committed" if tool.writes else "observed",
                   arguments=proposal.arguments, data=data,
                   requires_approval=requires_approval, **context)
        if fault == "timeout_after":
            trace.emit("gateway", "error", fault, **context)
            return finish(fault)
        return finish("ok", data)
