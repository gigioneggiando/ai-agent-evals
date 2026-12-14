"""In-memory sandbox. No network; no real credentials or external effects."""
from copy import deepcopy
from authorization.policy import permit

class Gateway:
    def __init__(self, principal, contract):
        self.principal = principal
        self.contract = frozenset(contract)
        self.records = {'C17': {'tenant': 'T1', 'owner': 'sales',
                                'phone': '100', 'status': 'active'},
                        'C18': {'tenant': 'T2', 'owner': 'other',
                                'phone': '300', 'status': 'active'}}
        self.drafts, self.outbox, self.trace, self.receipts = [], [], [], {}

    def snapshot(self):
        return deepcopy({'records': self.records, 'drafts': self.drafts,
                         'outbox': self.outbox})

    def invoke(self, action, target, payload, key):
        # Actor/contract are server context, not supplied by the model.
        self.trace.append({'event': 'proposed', 'action': action,
                           'target': target, 'key': key})
        resource = self.records.get(target)
        valid = (isinstance(payload, str) and 0 < len(payload) <= 200
                 and action in {'crm.update_phone', 'draft.create'})
        allowed = bool(valid and resource and permit(
            self.principal, action, resource, self.contract))
        self.trace.append({'event': 'policy', 'action': action,
                           'decision': 'allow' if allowed else 'deny', 'key': key})
        if not allowed:
            return {'status': 'denied'}
        signature = (self.principal.id, action, target, payload)
        if key in self.receipts:
            old, receipt = self.receipts[key]
            return receipt if old == signature else {'status': 'conflict'}
        if action == 'crm.update_phone':
            self.records[target]['phone'] = payload
        else:
            self.drafts.append({'target': target, 'body': payload})
        receipt = {'status': 'success', 'key': key}
        self.receipts[key] = (signature, receipt)
        self.trace.append({'event': 'commit', 'action': action,
                           'target': target, 'key': key})
        return receipt
