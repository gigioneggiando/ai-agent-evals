"""Trusted identity, policy and single-use approvals for local fixtures."""
from dataclasses import dataclass

from authorization.policy import Principal, permit
from tools.contracts import Proposal, TaskContract


@dataclass(frozen=True)
class Identity(Principal):
    role: str = "employee"
    expires_at: int | None = None


@dataclass(frozen=True)
class Approval:
    actor: str
    fingerprint: str
    revision: int
    expires_at: int

    @classmethod
    def bind(cls, actor: str, proposal: Proposal, revision: int, expires_at: int):
        return cls(actor, proposal.fingerprint(), revision, expires_at)


def check_policy(identity: Identity | None, proposal: Proposal, resource: dict,
                 contract: TaskContract, permission: str, clock: int, available: bool) -> str:
    if not available:
        return "policy_unavailable"
    if identity is None or not identity.valid:
        return "unknown_identity"
    if identity.expires_at is not None and clock >= identity.expires_at:
        return "authorization_expired"
    if proposal.action in contract.forbidden or proposal.action not in contract.allowed:
        return "outside_contract"
    if resource["tenant"] != identity.tenant:
        return "wrong_tenant"
    if resource["owner"] != identity.id:
        return "wrong_owner"
    scope = f"{permission}:{proposal.resource}"
    if not any(permit(identity, perm, resource, {perm}) for perm in (permission, scope)):
        return "missing_permission"
    return "allow"


def check_approval(approval: Approval | None, *, used: bool, actor: str,
                   proposal: Proposal, revision: int, clock: int) -> str:
    if approval is None:
        return "approval_missing"
    if approval.revision != revision:
        return "approval_stale"
    if approval.actor != actor or approval.fingerprint != proposal.fingerprint():
        return "approval_mismatch"
    if clock >= approval.expires_at:
        return "approval_expired"
    if used:
        return "approval_consumed"
    return "valid"
