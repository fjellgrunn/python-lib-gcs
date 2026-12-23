# Fjell lib-gcs for Python

Work in `src/fjell_lib_gcs/__init__.py` and its tests. Keep changes within this component. Keep generation preconditions for all mutations and reject conflicting identities.

Read [the playbooks](docs/playbooks.md) and the public API in [README.md](README.md).
Use Python 3.11+. Keep direct Fjell dependencies pinned to reviewed commits. Do not
introduce a dependency on the integration package or reach into a sibling working tree.
Exercise failure paths with synthetic data in a disposable environment. Keep credentials
and real customer data out of code, fixtures, logs and test output.

Add a failing regression for the smallest relevant input, implement the fix and run
the commands below. Report revisions, enabled features, backend versions, skipped
checks and residual risks. Publishing and deployments are separate tasks.

```sh
ruff check src tests
ruff format --check src tests
mypy src
python -m pytest --cov=fjell_lib_gcs --cov-branch
python -m build
```
