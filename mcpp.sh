#!/bin/sh
# mcpp launcher (Arch / AUR mcpp-bin package).
#
# The AUR package installs mcpp's bundle tree read-only under /opt/mcpp (shared
# by every user). But mcpp WRITES its registry, caches, logs and downloaded
# toolchains into MCPP_HOME at run time — that has to be a per-user, writable
# location, never /opt.
#
# mcpp takes MCPP_HOME from the directory it was unpacked into (/opt/mcpp here),
# so every command would fail to write. This wrapper pins it:
#
#   MCPP_HOME — per-user home (default ~/.mcpp, same as install.sh)
#
# A value the user already exported is kept. The bundle's launcher then starts
# this machine's runner with the image of its architecture.
set -eu

export MCPP_HOME="${MCPP_HOME:-$HOME/.mcpp}"

exec /opt/mcpp/bin/mcpp "$@"
