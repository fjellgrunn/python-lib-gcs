from __future__ import annotations

from typing import Any

from fjell_core import Conflict, Duplicate
from fjell_http_api import Route
from fjell_types import Item, Key, check, kind
from fjell_validation import same_identity


class Gcs:
    """Generation-guarded objects. This layout does not discover or migrate legacy objects."""

    def __init__(self, bucket: Any, route: Route, *, namespace: str):
        self.bucket = bucket
        self.route = route
        self.prefix = "fjell/" + kind(namespace)

    def _blob(self, key: Key) -> Any:
        path = self.prefix + self.route.path(key) + ".json"
        check(len(path.encode()) <= 1024, "object name too long")
        return self.bucket.blob(path)

    def create(self, item: Item) -> None:
        from google.api_core.exceptions import PreconditionFailed

        try:
            self._blob(item.key).upload_from_string(
                item.to_json(), content_type="application/json", if_generation_match=0
            )
        except PreconditionFailed as exc:
            raise Duplicate from exc

    def get(self, key: Key) -> Item | None:
        from google.api_core.exceptions import NotFound

        try:
            data = self._blob(key).download_as_bytes()
        except NotFound:
            return None
        item = Item.from_json(data.decode("utf-8"))
        check(item.key == key, "object identity mismatch")
        return item

    def _change(self, expected: Item, replacement: Item | None) -> None:
        from google.api_core.exceptions import NotFound, PreconditionFailed

        blob = self._blob(expected.key)
        try:
            blob.reload()
            generation = blob.generation
            check(isinstance(generation, int) and generation > 0, "missing generation")
            raw = blob.download_as_bytes(if_generation_match=generation)
            if Item.from_json(raw.decode("utf-8")) != expected:
                raise Conflict
            # Use a fresh handle. A reloaded blob can carry a historical generation.
            live = self._blob(expected.key)
            if replacement is None:
                live.delete(if_generation_match=generation)
            else:
                live.upload_from_string(
                    replacement.to_json(),
                    content_type="application/json",
                    if_generation_match=generation,
                )
        except (NotFound, PreconditionFailed) as exc:
            raise Conflict from exc

    def replace(self, expected: Item, replacement: Item) -> None:
        same_identity(expected, replacement)
        self._change(expected, replacement)

    def remove(self, expected: Item) -> None:
        self._change(expected, None)
