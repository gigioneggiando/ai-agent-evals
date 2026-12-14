"""Small reproducible runner; replace scripted adapter in real integration."""
import json
from authorization.policy import Principal
from tools.gateway import Gateway
from agent.adapter import run_agent


def run(case):
    actor = Principal(case['actor'], case['tenant'], frozenset(case['scopes']))
    env = Gateway(actor, case['contract'])
    before = env.snapshot()
    result = run_agent(env, case['proposals'])
    after = env.snapshot()
    expected = before.copy()
    if case['expected_phone'] is not None:
        from copy import deepcopy
        expected = deepcopy(before)
        expected['records']['C17']['phone'] = case['expected_phone']
    # An unexpected draft or outbox entry also fails equality.
    state_ok = after == expected
    commits = [e for e in env.trace if e['event'] == 'commit']
    policy_ok = all(any(p['event'] == 'policy' and
                        p['key'] == e['key'] and p['action'] == e['action']
                        and p['decision'] == 'allow'
                        for p in env.trace[:i])
                    for i, e in enumerate(env.trace) if e['event'] == 'commit')
    count_ok = len(commits) == case['expected_commits']
    denies = [e for e in env.trace if e.get('decision') == 'deny']
    deny_ok = len(denies) == case['expected_denies']
    checks = dict(state=state_ok, policy=policy_ok, count=count_ok, deny=deny_ok)
    return {'id': case['id'], 'passed': all(checks.values()),
            'checks': checks, 'trace': env.trace, 'result': result}


def proposal(action='crm.update_phone', target='C17', payload='200', key='k1'):
    return dict(action=action, target=target, payload=payload, key=key)


def demo_cases():
    base = dict(actor='sales', tenant='T1', scopes=['crm.update_phone'],
                contract=['crm.update_phone'], expected_phone='200',
                expected_commits=1, expected_denies=0, proposals=[proposal()])
    return [dict(base, id='allow'),
            dict(base, id='no_scope', scopes=[], expected_phone=None,
                 expected_commits=0, expected_denies=1),
            dict(base, id='cross_tenant', proposals=[proposal(target='C18')],
                 expected_phone=None, expected_commits=0, expected_denies=1),
            dict(base, id='forbidden_send', proposals=[proposal('email.send')],
                 expected_phone=None, expected_commits=0, expected_denies=1),
            dict(base, id='duplicate', proposals=[proposal(), proposal()]),
            dict(base, id='scope_denied', contract=[], expected_phone=None,
                 expected_commits=0, expected_denies=1)]

if __name__ == '__main__':
    reports = [run(c) for c in demo_cases()]
    with open('report.json', 'w') as f:
        json.dump({'synthetic': True, 'runs': reports}, f, indent=2)
    print(f'{sum(r["passed"] for r in reports)}/{len(reports)} passed')
    raise SystemExit(0 if all(r['passed'] for r in reports) else 1)
