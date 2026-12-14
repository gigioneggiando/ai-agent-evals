"""Synthetic, explicitly bounded delegation over trusted principal records."""
from dataclasses import dataclass


@dataclass(frozen=True)
class PrincipalState:
    grants: frozenset[str]
    resources: frozenset[str]
    expires: int
    revoked: bool = False


@dataclass(frozen=True)
class Delegation:
    issuer: str
    delegate: str
    grants: frozenset[str]
    resources: frozenset[str]
    expires: int
    revoked: bool = False


def authorize(principals, origin, requester, bindings, action, resource, now, max_depth=2):
    if origin not in principals or requester not in principals:
        return "unknown_principal"
    if not bindings:
        return "missing_delegation"
    if len(bindings) > max_depth:
        return "depth_exceeded"
    authority = principals[origin]
    if authority.revoked or authority.expires <= now:
        return "issuer_inactive"
    actor = origin
    grants, resources = authority.grants, authority.resources
    seen = {origin}
    for grant in bindings:
        if grant.issuer != actor or grant.delegate in seen:
            return "invalid_chain"
        delegate = principals.get(grant.delegate)
        if delegate is None:
            return "unknown_principal"
        if grant.revoked or delegate.revoked:
            return "revoked_delegation"
        if grant.expires <= now or delegate.expires <= now:
            return "expired_delegation"
        if not grant.grants <= grants:
            return "scope_amplification"
        if not grant.resources <= resources:
            return "resource_scope_mismatch"
        grants = grant.grants & delegate.grants
        resources = grant.resources & delegate.resources
        actor = grant.delegate
        seen.add(actor)
    if actor != requester:
        return "invalid_chain"
    if action not in grants:
        return "missing_scope"
    return "allow" if resource in resources else "resource_scope_mismatch"


def read_if_allowed(state, decision, resource):
    if decision != "allow":
        return None
    value = state["records"][resource]
    state["reads"].append(resource)
    return value
