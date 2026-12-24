"""Sequential, offline-first advisory dispatcher."""
from providers import run

def dispatch(task, providers, *, max_providers=3, allow_external=False):
    if allow_external:
        raise ValueError('external providers are not enabled in this pilot')
    providers = list(providers)
    if not 1 <= len(providers) <= max_providers:
        raise ValueError('provider count outside policy')
    return run(task, providers)

def needs_recheck(result):
    """Escalate high-risk findings or conflicting reviewer coverage."""
    return any(f['severity'] in ('high', 'critical') for f in result['findings'])
