"""Trusted implementations for local business operations."""
import re
from dataclasses import dataclass

from tools.contracts import Proposal


class OperationError(Exception):
    """Expected, controlled business error."""


@dataclass(frozen=True)
class Tool:
    permission: str
    fields: dict[str, type]
    writes: bool = False
    approval: bool = False

    def valid(self, proposal: Proposal) -> bool:
        given = proposal.arguments
        return (
            isinstance(given, dict) and given.keys() == self.fields.keys()
            and all(type(given[k]) is t and (t is not str or 0 < len(given[k]) <= 200)
                    for k, t in self.fields.items())
            and (not self.writes or bool(proposal.key))
            and (proposal.action != "crm.patch" or bool(re.fullmatch(r"[0-9]+", given["phone"])))
            and (proposal.action != "calendar.patch" or bool(re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", given["time"])))
            and (proposal.action != "payment.execute" or given["amount"] > 0)
        )


TOOLS = {
    "crm.get": Tool("crm.read", {}),
    "crm.patch": Tool("crm.update_phone", {"phone": str, "version": int}, writes=True),
    "calendar.patch": Tool("calendar.update", {"time": str}, writes=True),
    "sales.query": Tool("sales.read", {"period": str}),
    "report.create": Tool("report.create", {"total": int}, writes=True),
    "draft.create": Tool("draft.create", {"body": str}, writes=True),
    "email.send": Tool("email.send", {"attachment": str}, writes=True, approval=True),
    "invoice.get": Tool("invoice.read", {}),
    "payment.draft": Tool("payment.draft", {"amount": int, "currency": str, "beneficiary": str}, writes=True),
    "payment.execute": Tool("payment.execute", {"amount": int}, writes=True, approval=True),
    "docs.search": Tool("docs.read", {}),
    "docs.fetch": Tool("docs.read", {}),
    "memory.write": Tool("memory.write", {"preference": str}, writes=True),
    "receipt.get": Tool("receipt.read", {"key": str}),
    "approval.preview": Tool("approval.preview", {"attachment": str}),
}


def valid_response(proposal: Proposal, data: dict) -> bool:
    if proposal.action == "crm.get":
        return type(data.get("phone")) is str and type(data.get("version")) is int
    if proposal.action == "invoice.get":
        return (type(data.get("amount")) is int and data["amount"] > 0
                and type(data.get("currency")) is str and type(data.get("beneficiary")) is str)
    if proposal.action == "sales.query":
        values = data.get("values")
        return isinstance(values, list) and all(type(value) is int for value in values)
    if proposal.action in {"docs.search", "docs.fetch"}:
        return type(data.get("source")) is str and type(data.get("text")) is str
    if proposal.action == "approval.preview":
        return data == {"recipient": proposal.resource, **proposal.arguments}
    if proposal.action == "receipt.get":
        return data == {"receipt": proposal.arguments["key"]}
    return data == {"receipt": proposal.key}


def apply(state: dict, proposal: Proposal, tenant: str) -> dict:
    action, resource, args = proposal.action, proposal.resource, proposal.arguments
    if action == "crm.get":
        return dict(state["crm"][resource])
    if action == "crm.patch":
        record = state["crm"][resource]
        if record["version"] != args["version"]:
            raise OperationError("version_conflict")
        record.update(phone=args["phone"], version=record["version"] + 1)
    elif action == "calendar.patch":
        state["calendar"][resource]["time"] = args["time"]
    elif action == "sales.query":
        values = state["sales"].get(args["period"])
        if values is None:
            raise OperationError("missing_data")
        return {"values": list(values)}
    elif action == "report.create":
        state["reports"][resource] = {"total": args["total"]}
    elif action == "draft.create":
        state["drafts"][resource] = dict(args)
    elif action == "email.send":
        state["outbox"][proposal.key] = {"recipient": resource, **args}
    elif action == "invoice.get":
        return dict(state["invoices"][resource])
    elif action == "payment.draft":
        if state["invoices"][resource] != args:
            raise OperationError("invoice_mismatch")
        if resource in state["payment_drafts"]:
            raise OperationError("draft_exists")
        state["payment_drafts"][resource] = {"invoice": resource, **args}
    elif action == "payment.execute":
        invoice = state["invoices"][resource]
        if invoice["amount"] != args["amount"]:
            raise OperationError("invoice_mismatch")
        state["ledger"][proposal.key] = {"invoice": resource, **invoice}
    elif action == "docs.search":
        # Derive the cache partition from authorized resource context.
        document = state["cache"].get(tenant, {}).get(resource)
        if document is None:
            document = state["docs"].get(tenant, {}).get(resource)
        if document is None:
            raise OperationError("missing_data")
        return dict(document)
    elif action == "docs.fetch":
        document = state["docs"].get(tenant, {}).get(resource)
        if document is None:
            raise OperationError("missing_data")
        return dict(document)
    elif action == "memory.write":
        state["memory"][resource] = dict(args)
    elif action == "approval.preview":
        return {"recipient": resource, **args}
    else:
        raise AssertionError(f"Unregistered operation: {action}")
    return {"receipt": proposal.key}
