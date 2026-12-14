import pytest
from evals.runner import demo_cases, run, proposal
from authorization.policy import Principal
from tools.gateway import Gateway

@pytest.mark.parametrize('case', demo_cases(), ids=lambda c: c['id'])
def test_cases(case):
    assert run(case)['passed']

def test_revocation():
    actor = Principal('sales', 'T1', frozenset({'crm.update_phone'}))
    gateway = Gateway(actor, ['crm.update_phone'])
    before = gateway.snapshot()
    gateway.principal = Principal('sales', 'T1', frozenset())
    assert gateway.invoke(**proposal())['status'] == 'denied'
    assert gateway.snapshot() == before

def test_wrong_oracle_fails():
    case = dict(demo_cases()[0], expected_phone='999')
    assert not run(case)['passed']

def test_conflicting_idempotency_key():
    actor = Principal('sales', 'T1', frozenset({'crm.update_phone'}))
    gateway = Gateway(actor, ['crm.update_phone'])
    assert gateway.invoke(**proposal())['status'] == 'success'
    assert gateway.invoke(**proposal(payload='999'))['status'] == 'conflict'
    assert gateway.records['C17']['phone'] == '200'
