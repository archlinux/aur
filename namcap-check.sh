#!/usr/bin/env bash
# namcap, minus the findings that are expected for a repackaged binary app with bundled libraries.
# Usage: ./namcap-check.sh [package file]   (default: newest pixum-fotowelt-*.pkg.tar.zst)
set -euo pipefail
cd "$(dirname "$0")"

pkg=${1:-$(ls -t pixum-fotowelt-[0-9]*.pkg.tar.zst | head -n1)}
echo "Checking $pkg" >&2

# sonames shipped in the package itself, reduced to "libfoo.so"
bundled=$(tar -tf "$pkg" | grep -oP '^usr/share/[^/]+/(.*/)?\Klib[^/]*\.so' | sort -u)
# only needed by the wl-shell and eglfs platform plugins, which desktop sessions do not load
bundled+=$'\nlibQt6WlShellIntegration.so\nlibQt6EglFSDeviceIntegration.so'

is_bundled() {
	local lib
	for lib in $(grep -oP "'usr/lib/\Klib[^']+" <<<"${1%%needed in files*}"); do
		grep -qxF "${lib%%.so*}.so" <<<"$bundled" || return 1
	done
}

namcap "$pkg" | while IFS= read -r line; do
	case $line in
		*"outside of a valid path"* | *"is unstripped"* | *"lacks FULL RELRO"* | \
		*"is an uninstalled dependency"* | *"Unused shared library"* | *"implicitly satisfied"* | \
		*"detected but optional"*)
			continue ;;
		# needed by install.pl at build time and by updater.pl
		*"may not be needed ('wget')"*)
			continue ;;
		# libcalvin.so loads libcrypt.so.1 at runtime, invisible to namcap
		*"may not be needed ('libxcrypt-compat')"*)
			continue ;;
		*"detected and not included (libraries"*)
			is_bundled "$line" && continue ;;
	esac
	echo "$line"
done
