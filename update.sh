#!/usr/bin/env bash
# Bump capy-ai-bin to the latest release published at capy.ai.
#
# The capy.ai download links redirect to a versioned file, e.g.
#   https://capy.ai/download/linux/x64/appimage
#     -> https://downloads.capy.ai/stable/capy-0.13.1-x86_64.AppImage
# so the version is read from the redirect target without downloading anything.
#
# Usage: ./update.sh [-c|--check] [-f|--force]
#   -c, --check   only report whether a newer version exists (exit 1 if so)
#   -f, --force   rewrite PKGBUILD/.SRCINFO even if the version is unchanged
set -euo pipefail

cd "$(dirname "$(readlink -f "$0")")"

check_only=0
force=0
for arg in "$@"; do
  case $arg in
    -c|--check) check_only=1 ;;
    -f|--force) force=1 ;;
    -h|--help) sed -n '2,12s/^# \{0,1\}//p' "$0"; exit 0 ;;
    *) echo "unknown option: $arg" >&2; exit 2 ;;
  esac
done

for cmd in curl updpkgsums makepkg vercmp; do
  command -v "$cmd" >/dev/null || { echo "missing required command: $cmd" >&2; exit 1; }
done

# Print the URL that a capy.ai download link redirects to.
resolve() {
  curl -fsS -o /dev/null -w '%{redirect_url}' "https://capy.ai/download/linux/$1/appimage"
}

# Extract the version from a downloads.capy.ai file URL.
version_of() {
  local re='/capy-([0-9][0-9A-Za-z.]*)-'"$2"'\.AppImage$'
  [[ $1 =~ $re ]] || { echo "unexpected download URL for $2: '$1'" >&2; exit 1; }
  printf '%s\n' "${BASH_REMATCH[1]}"
}

new_x64=$(version_of "$(resolve x64)" x86_64)
new_arm64=$(version_of "$(resolve arm64)" arm64)

if [[ $new_x64 != "$new_arm64" ]]; then
  echo "x86_64 ($new_x64) and arm64 ($new_arm64) versions differ; not updating" >&2
  exit 1
fi
new=$new_x64
old=$(sed -n 's/^pkgver=//p' PKGBUILD)

echo "current: $old"
echo "latest:  $new"

if [[ $new == "$old" && $force -eq 0 ]]; then
  echo "already up to date"
  exit 0
fi
if (( check_only )); then
  [[ $new == "$old" ]] && exit 0
  echo "update available"
  exit 1
fi

if [[ $new != "$old" && $(vercmp "$new" "$old") -lt 0 ]]; then
  echo "latest ($new) is older than current ($old); refusing to downgrade" >&2
  exit 1
fi

# Keep a backup so a failed download doesn't leave PKGBUILD at the new pkgver
# with the old checksums (a rerun would then wrongly report "up to date").
cp PKGBUILD PKGBUILD.orig
cp .SRCINFO .SRCINFO.orig
restore() {
  echo "update failed; restoring PKGBUILD and .SRCINFO (partial downloads are kept and resumed next run)" >&2
  mv -f PKGBUILD.orig PKGBUILD
  mv -f .SRCINFO.orig .SRCINFO
}
trap restore ERR INT TERM

if [[ $new != "$old" ]]; then
  sed -i -e "s/^pkgver=.*/pkgver=$new/" -e 's/^pkgrel=.*/pkgrel=1/' PKGBUILD
fi

# Downloads the AppImages for every arch and rewrites the sha256sums arrays.
# makepkg's default curl has no stall timeout; abort if the transfer drops
# below 10 KB/s for 60s, and let curl's retries resume from the .part file.
conf=$(mktemp)
cat > "$conf" <<EOF
source ${MAKEPKG_CONF:-/etc/makepkg.conf}
DLAGENTS=("https::/usr/bin/curl -qgb '' -fLC - --retry 5 --retry-delay 3 --retry-all-errors --speed-limit 10240 --speed-time 60 -o %o %u")
EOF
MAKEPKG_CONF=$conf updpkgsums
rm -f "$conf"
makepkg --printsrcinfo > .SRCINFO

trap - ERR INT TERM
rm -f PKGBUILD.orig .SRCINFO.orig

echo
git --no-pager diff --stat -- PKGBUILD .SRCINFO
echo
echo "Updated to $new. Test with 'makepkg -si', then commit:"
echo "  git commit -am 'Update to $new' && git push"
