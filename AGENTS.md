# Using fjell-lib-gcs 0.1.0a1 with an agent

Object stores address bytes by name. Track both the mapping from Item keys to object names and the generation observed by a writer.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `Gcs`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Supply a bucket, typed route and namespace. Verify the generation observed before replacement and deletion. Cover a wrong embedded key and missing generation in the fake client before testing cloud behavior.

**Skip it when appropriate.** A filesystem-only application gains no object-generation guarantees by adding a cloud client.

**First test.** Attempt to create the existing name again with a different body. Require an explicit conflict and read the original bytes back before deciding it was a retry.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.

---

## Working in the source repository

The following project notes apply to the source checkout. Some commands and links refer to tests or tools omitted from installed packages. Check the cited revision before comparing results.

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
