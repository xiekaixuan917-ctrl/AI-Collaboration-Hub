# Review Council offline pilot

Run from this directory:

```sh
python -m unittest discover -v
```

This prototype accepts in-memory task text and mock findings only. It does not call external APIs, execute task text, write reports, or grant GitHub approvals. Do not send secrets or sensitive diffs to external providers without explicit authorization. Real providers must fail closed on invalid responses and never turn errors into passing reviews. Formal GitHub review and branch protection remain independent.

Current scope: aggregate.py, providers.py, test_council.py. Tests are committed but have not yet been executed by the authoring agent. Use Python 3 and no third-party packages.
