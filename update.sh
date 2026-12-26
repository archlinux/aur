#!/bin/bash
# Checks GitHub for a newer Pomme client release, updates PKGBUILD/.SRCINFO
# accordingly, and commits the result. Meant to be run periodically (e.g.
# from cron or a CI schedule) from within this repo.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

repo="PommeMC/Client"
pkgbuild="PKGBUILD"

if [[ -n "$(git status --porcelain --untracked-files=no)" ]]; then
	echo "Working tree not clean, aborting" >&2
	exit 1
fi

current_ver=$(awk -F= '/^pkgver=/{print $2}' "$pkgbuild")
current_mc=$(awk -F= '/^_mc=/{print $2}' "$pkgbuild")

# Stable releases are tagged client-v<version>+<mc version>; skip pre-releases (nightlies).
latest_tag=$(curl -fsSL "https://api.github.com/repos/$repo/releases" \
	| jq -r '[.[] | select((.prerelease | not) and (.tag_name | startswith("client-v")))][0].tag_name // empty' \
	| sed -E 's/^client-v//')

if [[ -z "$latest_tag" ]]; then
	echo "Could not determine latest client release tag" >&2
	exit 1
fi

latest_ver=${latest_tag%%+*}
latest_mc=${latest_tag#*+}

if [[ "$latest_ver" == "$current_ver" && "$latest_mc" == "$current_mc" ]]; then
	echo "Already up to date (pkgver=$current_ver)"
	exit 0
fi

echo "Updating $current_ver+$current_mc -> $latest_ver+$latest_mc"

workdir=$(mktemp -d)
trap 'rm -rf "$workdir"' EXIT

sed -i \
	-e "s/^pkgver=.*/pkgver=$latest_ver/" \
	-e "s/^_mc=.*/_mc=$latest_mc/" \
	-e "s/^pkgrel=.*/pkgrel=1/" \
	"$pkgbuild"

# Downloads every source and rewrites the checksums.
SRCDEST="$workdir" updpkgsums

makepkg --printsrcinfo > .SRCINFO

echo "Verifying build"
makepkg -f --clean
rm -f ./*.zip
rm -rf pkg src

git add "$pkgbuild" .SRCINFO
git commit -m "Update to v$latest_ver"

echo "Updated to v$latest_ver and committed."

# Exit code 10 tells check-and-push-aur.sh that a new version was built and committed
# (0 = already up to date, anything else = error). The built package is left in place for it to install.
exit 10
