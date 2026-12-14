"""Pure policy: trusted principal and server-owned contract, never model claims."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Principal:
    id: str
    tenant: str
    scopes: frozenset[str]
    valid: bool = True

def permit(actor, action, resource, contract):
    return (actor.valid and actor.tenant == resource['tenant']
            and action in actor.scopes and action in contract
            and resource['owner'] == actor.id)
