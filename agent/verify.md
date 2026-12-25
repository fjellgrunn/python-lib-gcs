# Verify fjell-lib-gcs 0.1.0a1

## Reproduce from source

[Baseline 0.1.0a1 at 72984c151f6b](https://github.com/fjellgrunn/python-lib-gcs/tree/72984c151f6ba032e56a2f632e6cec3fd06e0024) · [Evidence file](https://github.com/fjellgrunn/python-lib-gcs/blob/72984c151f6ba032e56a2f632e6cec3fd06e0024/tests/test_contract.py)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Start in a fresh Python 3.11+ virtual environment with Git available. Read skipped-test reasons. A skipped service case gives no backend result. Use the fake transport first. Any object write requires an emulator or a separately approved isolated bucket.

```sh
python -m pip install -e '.[dev]'
python -m pip check
python -m pytest -q tests/test_contract.py
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Use a fake client or isolated bucket. Map the same local number under two owners, record the computed object names and read both complete bodies.
2. **Observe success.** Each owner resolves to its own object, and a round trip recovers the exact key, including zero.
3. **Break one assumption.** Attempt to create the existing name again with a different body. Require an explicit conflict and read the original bytes back before deciding it was a retry.
4. **Check the boundary.** A name prefix is no permission grant. Any change to separators, escaping or sharding needs a legacy-read plan and a separate access review.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Show two synthetic names, the write precondition and final content checks. Omit signed URLs.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
