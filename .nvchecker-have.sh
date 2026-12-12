#!/bin/sh
# Baseline for check_for_updates_maintained.sh. pkgver is permanently 2.7.18
# (final CPython 2 release); what moves is the Gentoo patchset pinned in
# _gentoo_patches, so report pkgver_p<pinned> and let the script compare that
# against .nvchecker.toml's pkgver_p<latest>. Rationale: memory/python2.md.
v=$(sed -n 's/^pkgver=//p' PKGBUILD)
pin=$(sed -n 's/^_gentoo_patches=.*_p\([0-9]*\)".*/\1/p' PKGBUILD)
[ -n "$v" ] && [ -n "$pin" ] || exit 0
echo "${v}_p${pin}"
