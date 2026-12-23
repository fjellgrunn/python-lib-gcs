import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from uuid import uuid4

import pytest
from fjell_core import Conflict, Duplicate
from fjell_http_api import Route, Segment
from fjell_types import Invalid, Item, Key, loads
from google.auth.credentials import AnonymousCredentials
from google.cloud import storage

from fjell_lib_gcs import Gcs

ITEMS = loads((Path(__file__).parent.parent / "fixtures/items.json").read_text())
ENTRY = ITEMS[2]

ROUTE = Route(
    (
        Segment("accounts", "account"),
        Segment("statements", "statement"),
        Segment("entries", "entry", "int"),
    )
)
PATH = "/accounts/acct-7/statements/2026-11/entries/0"
HOST = "http://127.0.0.1:8788"
ENV = "STORAGE_EMULATOR_HOST"


def make(namespace):
    assert os.environ[ENV] == HOST
    client = storage.Client(
        project="demo-fjell",
        credentials=AnonymousCredentials(),
        client_options={"api_endpoint": HOST},
    )
    bucket = client.create_bucket("demo-fjell-" + uuid4().hex)
    return Gcs(bucket, ROUTE, namespace=namespace)


def corrupt(store, wrong):
    store._blob(ENTRY.key).upload_from_string(wrong.to_json(), content_type="application/json")


def test_reject_oversize_and_unversioned():
    route = Route(tuple(Segment("children", "child") for _ in range(6)))
    key = Key("child", "a" * 256)
    for _ in range(5):
        key = key.child("child", "a" * 256)
    with pytest.raises(Invalid):
        Gcs(None, route, namespace="safe").get(key)

    class Unversioned:
        generation = None

        def blob(self, path):
            return self

        def reload(self):
            pass

    with pytest.raises(Invalid):
        Gcs(Unversioned(), ROUTE, namespace="safe").remove(ENTRY)


def test_invalid_namespace_or_wrong_key():
    with pytest.raises(Invalid):
        Gcs(None, ROUTE, namespace="../escape")
    with pytest.raises(Invalid):
        Gcs(None, ROUTE, namespace="lab").replace(ENTRY, ITEMS[-1])
    with pytest.raises(Invalid):
        Gcs(None, ROUTE, namespace="lab").get(ITEMS[0].key)


@pytest.mark.skipif(not os.getenv(ENV), reason="use tests/with-emulator.sh")
def test_emulator_round_trip_race_and_parent_scope():
    store = make("run" + uuid4().hex)
    assert store.get(ENTRY.key) is None
    store.create(ENTRY)
    changed = ENTRY.with_fields(category="updated")
    with pytest.raises(Duplicate):
        store.create(changed)
    assert store.get(ENTRY.key) == ENTRY
    store.replace(ENTRY, changed)
    with pytest.raises(Conflict):
        store.replace(ENTRY, ENTRY)
    with pytest.raises(Conflict):
        store.remove(ENTRY)
    assert store.get(ENTRY.key) == changed
    store.remove(changed)
    with pytest.raises(Conflict):
        store.remove(changed)
    assert store.get(ENTRY.key) is None
    other = Key("account", "acct-8").child("statement", "2026-11").child("entry", 0)
    foreign = Item({**ENTRY.to_dict(), "key": other.to_dict()})
    store.create(foreign)

    def attempt(n):
        item = ENTRY.with_fields(revision=n)
        try:
            store.create(item)
        except Duplicate:
            return None
        return item

    with ThreadPoolExecutor(2) as pool:
        winners = [i for i in pool.map(attempt, [1, 2]) if i is not None]
    assert winners == [store.get(ENTRY.key)]
    assert store.get(other) == foreign
    corrupt(store, foreign)
    with pytest.raises(Invalid):
        store.get(ENTRY.key)


@pytest.mark.skipif(not os.getenv(ENV), reason="use tests/with-emulator.sh")
@pytest.mark.parametrize("deleting", [False, True])
def test_guarded_operations_keep_a_concurrent_write(monkeypatch, deleting):
    store = make("run" + uuid4().hex)
    rival = Gcs(store.bucket, ROUTE, namespace=store.prefix.split("/")[1])
    newer = ENTRY.with_fields(revision=12)
    store.create(ENTRY)
    original = store._blob
    calls = 0

    def interleave(key):
        nonlocal calls
        calls += 1
        # _change obtains a fresh live handle after reading the pinned generation.
        if calls == 2:
            rival.replace(ENTRY, newer)
        return original(key)

    monkeypatch.setattr(store, "_blob", interleave)
    with pytest.raises(Conflict):
        if deleting:
            store.remove(ENTRY)
        else:
            store.replace(ENTRY, ENTRY.with_fields(revision=8))
    assert calls == 2
    assert rival.get(ENTRY.key) == newer
