# Cloud Storage in Python · fjell-lib-gcs 0.1.0a1

Object stores address bytes by name. Track both the mapping from Item keys to object names and the generation observed by a writer.

## Check the fit

A filesystem-only application gains no object-generation guarantees by adding a cloud client.

A name prefix is no permission grant. Any change to separators, escaping or sharding needs a legacy-read plan and a separate access review.

## Locate the implementation

In a wheel use the package's guides directory. In a source checkout start at the repository root. Verify the distribution with importlib.metadata before importing application code. The expected entry in the distributed project is `fjell_lib_gcs/guides/AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/python-lib-gcs/tree/72984c151f6ba032e56a2f632e6cec3fd06e0024). Use the matching guide as an external reference.

This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

## Start with the public surface

`Gcs`

Supply a bucket, typed route and namespace. Verify the generation observed before replacement and deletion. Cover a wrong embedded key and missing generation in the fake client before testing cloud behavior.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/python-lib-gcs/blob/72984c151f6ba032e56a2f632e6cec3fd06e0024/tests/test_contract.py) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Use a fake client or isolated bucket. Map the same local number under two owners, record the computed object names and read both complete bodies.

Keep application policy separate from what a library demonstrates. Each owner resolves to its own object, and a round trip recovers the exact key, including zero. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-lib-gcs manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Use a fake client or isolated bucket. Map the same local number under two owners, record the computed object names and read both complete bodies. First propose a failing check. Attempt to create the existing name again with a different body. Require an explicit conflict and read the original bytes back before deciding it was a retry. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Show two synthetic names, the write precondition and final content checks. Omit signed URLs.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
