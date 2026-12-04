#!/usr/bin/env bash
# Lint the AUR package in this repository.
#
# The pre-commit hook runs the default static checks. Pass --full to also build
# the package and lint the resulting archive.
set -euo pipefail

cd -- "$(git rev-parse --show-toplevel)"

mode=static
case "${1:-}" in
"") ;;
--full) mode=full ;;
*)
	echo "usage: ${0##*/} [--full]" >&2
	exit 2
	;;
esac

# Commit exactly what was linted; a partially staged PKGBUILD would make the
# .SRCINFO comparison below inspect the working tree instead of the commit.
if [[ ${AUR_LINT_PRECOMMIT:-} == 1 ]] && ! git diff --quiet -- PKGBUILD .SRCINFO; then
	echo "lint: stage all changes to PKGBUILD and .SRCINFO before committing" >&2
	exit 1
fi

# namcap reports errors on stdout but still exits 0, so its status is useless
namcap_errors=0
run_namcap() {
	local output
	output=$(namcap "$1")
	printf '%s\n' "$output"
	if grep -q ' E: ' <<<"$output"; then
		namcap_errors=1
	fi
}

# AUR rejects subdirectories, so LICENSES/ cannot be committed; it is created
# locally with `reuse download 0BSD`
if [[ ! -f LICENSES/0BSD.txt ]]; then
	echo "lint: run 'reuse download 0BSD' to provide the license text" >&2
	exit 1
fi

tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT

# .SRCINFO is the metadata the AUR serves; it has to match the PKGBUILD
makepkg --printsrcinfo >"$tmp"
if ! diff -u .SRCINFO "$tmp"; then
	echo "lint: .SRCINFO is stale; run: makepkg --printsrcinfo > .SRCINFO" >&2
	exit 1
fi

run_namcap PKGBUILD
reuse lint
shellcheck --shell=bash --exclude=SC2034,SC2154 PKGBUILD
shfmt -d -ci PKGBUILD
git diff --cached --check

if ((namcap_errors)); then
	echo "lint: namcap reported errors" >&2
	exit 1
fi

if [[ $mode == full ]]; then
	makepkg --force --nodeps
	for pkg in ./*.pkg.tar.zst; do
		[[ -e $pkg ]] || continue
		run_namcap "$pkg"
	done
	if ((namcap_errors)); then
		echo "lint: namcap reported errors in the built package" >&2
		exit 1
	fi
	# a VCS build bumps pkgver in the PKGBUILD, which makes .SRCINFO stale
	if ! git diff --quiet -- PKGBUILD .SRCINFO; then
		echo "lint: build changed PKGBUILD; regenerate .SRCINFO and commit it" >&2
		exit 1
	fi
fi

echo "lint: ok"
