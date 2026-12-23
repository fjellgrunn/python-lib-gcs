# Fjell lib-gcs for Python playbooks

## Change the component

1. Create an unused disposable bucket and namespace. Try numeric entry zero in two accounts.
2. Race two creates and verify the first complete value remains readable. Inspect the
   generation-zero precondition, including after a retry.
3. Change a record between reading its generation and a mutation. Require a conflict
   and keep the new object. Retry against a fresh full snapshot.
4. Test identity mismatches in stored JSON and paths longer than the service limit.
5. Verify access policies and signed URL handling separately in your application.

## Verify in isolation

Use a clean checkout with Python 3.11+ and Git. The following commands exercise this package.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
ruff check src tests
ruff format --check src tests
mypy src
python -m pytest --cov=fjell_lib_gcs --cov-branch
python -m build
```

## Check downstream compatibility

Pin the new commit in a disposable checkout of the [Python integration repository](https://github.com/fjellgrunn/python).
Update each intervening dependent in order so all callers use one copy of each typed contract.
Re-run the account and storage exercises and compare the output with the
[shared fixture](https://github.com/fjellgrunn/graph-api/blob/main/fixtures/items.json).
Read the [cross-language playbook](https://getfjell.com/agents.html#exchange) before
changing identity, wire data or ordering. Preserve the last known working references
until downstream verification finishes. Restore those references if it fails.


## Test with an isolated emulator

On Linux with Docker, Bash, curl and sha256sum, run the same test used in CI.

```sh
bash tests/with-emulator.sh python -m pytest
```

The script starts a pinned, disposable emulator on loopback port 8788,
runs the tests and stops that container. Reserve the port before starting. No
cloud credentials are needed. The regular offline tests omit the emulator exercise.
An emulator cannot establish live IAM, quota or production consistency behavior.

The test script builds a pinned [emulator revision](https://github.com/fsouza/fake-gcs-server/commit/8426c55a045b0c410768237143eb3bfd1ba123c4)
in a disposable Go container. Version 1.56.1 ignored generation checks on deletes.
Keep the test that inserts another write immediately before a conditional delete.
Production code has no dependency on the emulator.
