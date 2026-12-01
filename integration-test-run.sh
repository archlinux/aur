#!/usr/bin/env sh
set -eu

SCRIPT_DIR=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd -P)

wait_ready() {
    incus wait archsysbox agent --timeout 300
    incus exec archsysbox -- systemctl is-system-running --wait
    incus exec archsysbox -- systemctl start network-online.target
}

# Create VM
incus launch images:archlinux archsysbox --vm --ephemeral \
    -c security.secureboot=false \
    -c limits.cpu=4 -c limits.memory=4GiB
wait_ready

# Install Docker & Sysbox
incus file push "${SCRIPT_DIR}/integration-test-bootstrap.sh" archsysbox/integration-test-bootstrap.sh
incus exec archsysbox -- sh /integration-test-bootstrap.sh

# Restart to apply any kernel updates, launch services, etc.
incus restart archsysbox
wait_ready

# Sysbox smoke test
incus exec archsysbox -- docker run --rm -i --runtime=sysbox-runc alpine:latest sh -c '
  apk add docker &&
  { dockerd >/var/log/dockerd.log 2>&1 & } &&
  until docker info >/dev/null 2>&1; do sleep 1; done &&
  docker run --rm debian:latest cat /etc/os-release'
