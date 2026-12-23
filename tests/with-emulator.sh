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
container=$(docker run --rm -d -p 127.0.0.1:8788:4443 \
  fsouza/fake-gcs-server@sha256:797ce226d62f947c009dc40246b30cfb456b8473d8241407f9d6f2c04e4d69ef \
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
