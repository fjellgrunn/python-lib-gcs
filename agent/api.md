# Source map · fjell-lib-gcs 0.1.0a1

Inspect `fjell_lib_gcs`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`Gcs`](https://github.com/fjellgrunn/python-lib-gcs/blob/72984c151f6ba032e56a2f632e6cec3fd06e0024/src/fjell_lib_gcs/__init__.py#L11) · declaration

Supply a bucket, typed route and namespace. Verify the generation observed before replacement and deletion. Cover a wrong embedded key and missing generation in the fake client before testing cloud behavior.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_reject_oversize_and_unversioned`](https://github.com/fjellgrunn/python-lib-gcs/blob/72984c151f6ba032e56a2f632e6cec3fd06e0024/tests/test_contract.py#L45)
- [`test_invalid_namespace_or_wrong_key`](https://github.com/fjellgrunn/python-lib-gcs/blob/72984c151f6ba032e56a2f632e6cec3fd06e0024/tests/test_contract.py#L66)
- [`test_emulator_round_trip_race_and_parent_scope`](https://github.com/fjellgrunn/python-lib-gcs/blob/72984c151f6ba032e56a2f632e6cec3fd06e0024/tests/test_contract.py#L76)
- [`test_guarded_operations_keep_a_concurrent_write`](https://github.com/fjellgrunn/python-lib-gcs/blob/72984c151f6ba032e56a2f632e6cec3fd06e0024/tests/test_contract.py#L117)

The [reference file](https://github.com/fjellgrunn/python-lib-gcs/blob/72984c151f6ba032e56a2f632e6cec3fd06e0024/tests/test_contract.py) comes from `72984c151f6ba032e56a2f632e6cec3fd06e0024`. Its SHA-256 is `68142018dbba724c54f7fd831eeb0ae70d9ab7cdd1724f594c9d1a2c2c44856b`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Attempt to create the existing name again with a different body. Require an explicit conflict and read the original bytes back before deciding it was a retry.

[Run the source checks](verify.md) · [Plan an integration](use.md)
