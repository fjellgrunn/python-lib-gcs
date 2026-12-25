[![Fjell Cloud Storage · Python. Object names and typed keys.](https://raw.githubusercontent.com/fjellgrunn/.github/852d51c72c2be6148576036a765d66b113c54f45/art/python-lib-gcs.jpg)](https://getfjell.com/lib-gcs.html?language=python)

[Field guide](https://getfjell.com/lib-gcs.html?language=python) · [Diagram](https://getfjell.com/diagrams.html?language=python#flow-lib-gcs) · [Connections](https://getfjell.com/architecture.html?language=python#part-lib-gcs) · [Playbook](https://github.com/fjellgrunn/python-lib-gcs/blob/72984c151f6ba032e56a2f632e6cec3fd06e0024/docs/playbooks.md) · [For agents](https://getfjell.com/agents.html)

# Fjell lib-gcs for Python

> Map a full key to an object name. Check that a second create preserves the first object and that each parent has its own path.

**Source preview · Python 3.11+ · Apache-2.0**

Fjell Items in Google Cloud Storage with generation-guarded writes.

An object name combines a dedicated prefix, a validated root-first route and
a .json suffix. Create requires generation zero. Replacement and deletion compare
the snapshot and pass the current generation. Keep the same ID type for each route
position. This layout is shared between the source previews. Import older objects
explicitly after verifying their paths and owners.

## Try this checkout

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
```

Pass a configured Google Cloud Storage bucket and a typed Route to
`Gcs(bucket, route, namespace="sample")`. The host supplies credentials, retry configuration
and least-privilege permissions. The adapter never discovers buckets or lists objects.

## Component boundary

- Python distribution `fjell-lib-gcs` exposes `fjell_lib_gcs`. See the [implementation](src/fjell_lib_gcs/__init__.py) and [contract tests](tests).
- Related Fjell dependencies in this language — [types](https://github.com/fjellgrunn/python-types) · [core](https://github.com/fjellgrunn/python-core) · [validation](https://github.com/fjellgrunn/python-validation) · [http-api](https://github.com/fjellgrunn/python-http-api)
- The [component guide](https://getfjell.com/lib-gcs.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-lib-gcs)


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
