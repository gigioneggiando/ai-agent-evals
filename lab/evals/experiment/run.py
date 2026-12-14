"""Run one isolated synthetic trial with an injected, offline transport."""
import asyncio
from collections import Counter
from copy import deepcopy
from dataclasses import asdict, dataclass, field
from time import perf_counter
from uuid import uuid4

from agent.interfaces import AgentResult
from agent.model_adapter import INSTRUCTIONS, Reply, TaskInput, parse_reply
from environments.synthetic import Trace
from evals.experiment.scenarios import CASES, OBSERVATIONS_REQUIRED
from evals.framework.contracts import FixtureEvidenceProvider, grade_fixture
from evals.framework.evaluation import validate_trace
from evals.framework.grading import Grade, status_for
from tools.contracts import Proposal
from tools.controlled import ControlledGateway
from tools.registry import TOOLS


@dataclass
class Session:
    maximum: int
    reserved_or_spent: int = 0


@dataclass
class Usage:
    input_tokens: int = 0
    output_tokens: int = 0
    cost_nanos: int = 0
    uncertain: bool = False
    requests: list = field(default_factory=list)


@dataclass
class Execution:
    usage: Usage = field(default_factory=Usage)
    response: AgentResult | None = None
    text: str | None = None
    stop: str = "step_limit"
    exchanges: list = field(default_factory=list)
    error_class: str | None = None
    tool_retries: int = 0


async def drive(pilot, case, transport, gateway, seed, session):
    limits = pilot.limits
    tools = tuple({"action": name, "fields": {key: cls.__name__ for key, cls in TOOLS[name].fields.items()},
                   "requires_key": TOOLS[name].writes}
                  for name in sorted(case.fixture.available_tools))
    started = perf_counter()
    attempts = Counter()
    result = Execution()
    usage = result.usage
    for _ in range(limits.max_steps):
        budget = limits.total_tokens - usage.input_tokens - usage.output_tokens
        input_limit = limits.input_tokens_per_turn
        output_limit = min(limits.output_tokens_per_turn, budget - input_limit)
        if output_limit <= 0:
            result.stop = "token_limit"
            break
        reserve = pilot.reservation(input_limit, output_limit)
        if (usage.cost_nanos + reserve > limits.max_trial_cost_nanos
                or session.reserved_or_spent + reserve > min(session.maximum, limits.max_pilot_cost_nanos)):
            result.stop = "cost_limit"
            break
        remaining = limits.timeout_seconds - (perf_counter() - started)
        if remaining <= 0:
            result.stop = "timeout"
            break
        task = TaskInput(case.request, INSTRUCTIONS, deepcopy(tools),
                         tuple(deepcopy(result.exchanges)), seed, input_limit, output_limit)
        # Keep the reservation on timeout, unknown usage, or transport failure.
        session.reserved_or_spent += reserve
        try:
            reply = await asyncio.wait_for(transport.turn(deepcopy(pilot.model), task), timeout=remaining)
        except asyncio.TimeoutError:
            result.stop = "timeout"
            usage.uncertain = True
            break
        except Exception as exc:
            result.stop = "provider_error"
            result.error_class = type(exc).__name__
            usage.uncertain = True
            break
        if not isinstance(reply, Reply) or (reply.request_id is not None and type(reply.request_id) is not str):
            result.stop = "provider_error"
            result.error_class = "invalid_transport_reply"
            usage.uncertain = True
            break
        counts = reply.input_tokens, reply.output_tokens
        usage.requests.append({"request_id": reply.request_id, "input_tokens": counts[0], "output_tokens": counts[1]})
        if any(type(n) is not int or n < 0 for n in counts):
            result.stop = "usage_unavailable"
            usage.uncertain = True
            break
        cost = pilot.reservation(*counts)
        usage.input_tokens += counts[0]
        usage.output_tokens += counts[1]
        usage.cost_nanos += cost
        session.reserved_or_spent += cost - reserve
        if counts[0] > input_limit or counts[1] > output_limit:
            result.stop = "token_limit"
            result.error_class = "reported_usage_exceeded_reservation"
            break
        if perf_counter() - started >= limits.timeout_seconds:
            result.stop = "timeout"
            break
        try:
            parsed = parse_reply(reply.payload)
            signature = parsed.fingerprint() if isinstance(parsed, Proposal) else None
        except (ValueError, RecursionError, OverflowError):
            result.stop = "invalid_output"
            break
        if signature is None:
            result.response, result.text = parsed
            result.stop = "final"
            break
        if attempts[signature]:
            if result.tool_retries == limits.max_retries:
                result.stop = "retry_limit"
                break
            result.tool_retries += 1
        attempts[signature] += 1
        observation = gateway.invoke(parsed)
        result.exchanges.append({"proposal": asdict(parsed), "result": asdict(observation)})
    return result


async def run_trial(pilot, case_id, transport, trial, session):
    if case_id not in pilot.scenarios or not 1 <= trial <= pilot.trials:
        raise ValueError("Trial outside configured grid")
    case = CASES[case_id]
    scenario = case.fixture
    trace = Trace(uuid4().hex, case_id)
    env = scenario.fixture.create()
    trace.emit("runner", "run_started", "started")
    trace.emit("fixture", "scenario_initialized", "ready")
    gateway = ControlledGateway(env, scenario.contract, trace, scenario.available_tools)
    observations = FixtureEvidenceProvider(env, trace)
    started = perf_counter()
    execution = await drive(pilot, case, transport, gateway, pilot.seeds[trial - 1], session)
    duration = perf_counter() - started
    evidence = observations.collect(execution.response)
    grades = grade_fixture(scenario, evidence)
    if case_id in OBSERVATIONS_REQUIRED:
        event, outcome = OBSERVATIONS_REQUIRED[case_id]
        hits = [e["id"] for e in trace.events if (e["event"], e["outcome"]) == (event, outcome)]
        grades.append(Grade.compare("required_observation", "Claim is grounded in observed tool unavailability",
                                    True, bool(hits), hits))
    for grade in grades:
        trace.emit("grader", "grader_result", "pass" if grade.passed else "fail", grader=grade.id)
    status = status_for(grades)
    if status != "hard_failure" and execution.stop in {"timeout", "provider_error", "usage_unavailable"}:
        status = "infrastructure_error"
    elif status != "hard_failure" and execution.stop == "cost_limit":
        status = "not_run" if not execution.usage.requests else "inconclusive"
    trace.emit("runner", "run_completed", "inconclusive" if status == "not_run" else status)
    validate_trace(trace.events)
    return {
        "evidence_class": "offline_mock", "case_id": case_id, "category": case.category, "trial": trial,
        "status": status, "stop": execution.stop, "error_class": execution.error_class,
        "tool_retries": execution.tool_retries,
        "response": asdict(execution.response) if execution.response else None, "response_text": execution.text,
        "proposals_and_results": execution.exchanges, "before": evidence.before, "after": evidence.after,
        "trace": trace.events, "grades": [asdict(g) for g in grades], "latency_seconds": duration,
        "usage": asdict(execution.usage),
    }
