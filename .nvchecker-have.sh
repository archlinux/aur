#!/bin/sh
# Baseline for check_for_updates_maintained.sh. Upstream ships release
# increments as a Debian-style revision on the tag (v<pkgver>-<_rev>), which
# this package carries in _rev, never in pkgver. Comparing nvchecker's answer
# ("${pkgver}-${_rev}") against a bare pkgver is a no-op: vercmp ignores the
# release when only one side has one, so `vercmp 1.1.0-4 1.1.0` is 0 and an
# upstream re-tag reads OK forever -- which is exactly how lunduke-term's
# v1.1.0-4 feature release hid in plain sight. Report pkgver-_rev so both
# sides speak the same units. Rationale: memory/lunduke-paint.md.
v=$(sed -n 's/^pkgver=//p' PKGBUILD)
rev=$(sed -n 's/^_rev=//p' PKGBUILD)
[ -n "$v" ] && [ -n "$rev" ] || exit 0
echo "${v}-${rev}"
