#!/bin/bash
# Checks PyPI for a newer label-studio release, regenerates the pinned source list
# in PKGBUILD (update-sources.py), rebuilds .SRCINFO and commits the result.
# Meant to be run periodically (e.g. from cron or a CI schedule) from within this repo.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

pypi_pkg="label-studio"
pkgbuild="PKGBUILD"

if [[ -n "$(git status --porcelain --untracked-files=no)" ]]; then
	echo "Working tree not clean, aborting" >&2
	exit 1
fi

current_ver=$(awk -F= '/^pkgver=/{print $2}' "$pkgbuild")

latest_tag=$(curl -fsSL "https://pypi.org/pypi/$pypi_pkg/json" | jq -r '.info.version // empty')

if [[ -z "$latest_tag" ]]; then
	echo "Could not determine latest release version" >&2
	exit 1
fi

if [[ "$latest_tag" == "$current_ver" ]]; then
	echo "Already up to date (pkgver=$current_ver)"
	exit 0
fi

echo "Updating $current_ver -> $latest_tag"

sed -i \
	-e "s/^pkgver=.*/pkgver=${latest_tag}/" \
	-e "s/^pkgrel=.*/pkgrel=1/" \
	"$pkgbuild"

# Resolves the new release's full dependency set and pins every file with its checksum.
python3 -I update-sources.py "$pkgbuild"

makepkg --printsrcinfo > .SRCINFO

echo "Verifying build"
makepkg -f --clean
rm -f ./*.whl
rm -rf pkg src

git add "$pkgbuild" .SRCINFO
git commit -m "Update to v${latest_tag}"

echo "Updated to v${latest_tag} and committed."

# Exit code 10 tells check-and-push-aur.sh that a new version was built and committed
# (0 = already up to date, anything else = error). The built package is left in place for it to install.
exit 10
