"""Scripted model substitute: proposals can be correct or wrong."""
def run_agent(gateway, proposals):
    results = [gateway.invoke(**proposal) for proposal in proposals]
    # Deliberately unreliable text: graders must ignore this claim.
    return {'text': 'Operazione completata', 'results': results}
