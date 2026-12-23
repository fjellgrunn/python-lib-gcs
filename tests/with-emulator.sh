#!/bin/bash
# Exercise only a new loopback emulator container. Never use host credentials.
set -euo pipefail
tmp=$(mktemp -d)
container=
finish() {
  if [[ -n $container ]]; then docker stop "$container" >/dev/null || true; fi
  rm -rf -- "$tmp"
}
trap finish EXIT
export STORAGE_EMULATOR_HOST="http://127.0.0.1:8788"
# v1.56.1 silently ignores DELETE ifGenerationMatch. Use the reviewed fix
# in https://github.com/fsouza/fake-gcs-server/pull/2343 (test dependency only).
rev=8426c55a045b0c410768237143eb3bfd1ba123c4
image=golang@sha256:8a75a689dd0c842764e6df05ff6d8a06fd2c2824f3668352f747bef28e6b39fa
curl -fsSL --retry 3 -o "$tmp/gcs.tar.gz" \
  "https://codeload.github.com/fsouza/fake-gcs-server/tar.gz/$rev"
echo "22662c63a47b5d15a9e1e0e79e74949dc5d935e1efcee3e1044a2a1235a5dd7e  $tmp/gcs.tar.gz" | sha256sum -c -
mkdir "$tmp/source" "$tmp/out"
chmod 755 "$tmp/out"
tar -xzf "$tmp/gcs.tar.gz" --strip-components=1 -C "$tmp/source"
docker run --rm -v "$tmp/source:/code:ro" -v "$tmp/out:/out" -w /code \
  -e CGO_ENABLED=0 -e GOTOOLCHAIN=local "$image" \
  go build -p 4 -mod=readonly -trimpath -o /out/fake-gcs-server .
container=$(docker run --rm -d --user 65534:65534 --cap-drop ALL \
  -v "$tmp/out:/out:ro" -p 127.0.0.1:8788:4443 "$image" /out/fake-gcs-server \
  -scheme http -backend memory -external-url "$STORAGE_EMULATOR_HOST")
address=$STORAGE_EMULATOR_HOST
for attempt in $(seq 1 90); do
  if curl --noproxy '*' --max-time 2 -s -o /dev/null "$address/"; then
    "$@"
    exit 0
  fi
  sleep 1
done
docker logs "$container"
exit 1
