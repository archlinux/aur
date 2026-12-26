#!/bin/bash
# Checks GitHub for a newer Apps2Samsung release, updates PKGBUILD/.SRCINFO
# accordingly, and commits the result. Meant to be run periodically (e.g.
# from cron or a CI schedule) from within this repo.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

repo="Apps2Samsung/Apps2Samsung"
pkgbuild="PKGBUILD"

if [[ -n "$(git status --porcelain --untracked-files=no)" ]]; then
	echo "Working tree not clean, aborting" >&2
	exit 1
fi

current_ver=$(awk -F= '/^pkgver=/{print $2}' "$pkgbuild")

release_json=$(curl -fsSL "https://api.github.com/repos/$repo/releases/latest")
# Match in-shell: piping the large JSON into `grep -m1` lets grep exit early,
# printf then dies of SIGPIPE, and pipefail + set -e abort the script silently.
latest_tag=""
if [[ $release_json =~ \"tag_name\":[[:space:]]*\"v?([^\"]+)\" ]]; then
	latest_tag="${BASH_REMATCH[1]}"
fi

if [[ -z "$latest_tag" ]]; then
	echo "Could not determine latest release tag" >&2
	exit 1
fi

if [[ "$latest_tag" == "$current_ver" ]]; then
	echo "Already up to date (pkgver=$current_ver)"
	exit 0
fi

echo "Updating $current_ver -> $latest_tag"

workdir=$(mktemp -d)
trap 'rm -rf "$workdir"' EXIT

sed -i \
	-e "s/^pkgver=.*/pkgver=${latest_tag}/" \
	-e "s/^pkgrel=.*/pkgrel=1/" \
	"$pkgbuild"

# Downloads every source (both architectures, LICENSE, NOTICE) and rewrites all checksums.
SRCDEST="$workdir" updpkgsums

makepkg --printsrcinfo > .SRCINFO

echo "Verifying build"
makepkg -f --clean
rm -f ./*.tar.gz
rm -rf pkg src

git add "$pkgbuild" .SRCINFO
git commit -m "Update to v${latest_tag}"

echo "Updated to v${latest_tag} and committed."

# Exit code 10 tells check-and-push-aur.sh that a new version was built and committed
# (0 = already up to date, anything else = error). The built package is left in place for it to install.
exit 10
