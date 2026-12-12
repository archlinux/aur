#!/usr/bin/env bash
# Check the official WorkBuddy international update feed and compare it with
# the version pinned in PKGBUILD. Exit 0 = up to date, exit 1 = update found.
#
# The feed publishes version, ZIP download URL and its sha256 — everything
# PKGBUILD needs except the Electron runtime version, which must be confirmed
# by extracting the new ZIP once (see note at the bottom).
set -euo pipefail

API="https://www.workbuddy.ai/v2/update?platform=workbuddy-darwin-x64"
PKGBUILD="$(dirname "$0")/PKGBUILD"

feed="$(curl -fsSL --retry 3 --retry-delay 2 --max-time 30 "$API")"
new_ver="$(printf '%s' "$feed" | sed -n 's/.*"version":"\([^"]*\)".*/\1/p')"
new_sha="$(printf '%s' "$feed" | sed -n 's/.*"sha256hash":"\([^"]*\)".*/\1/p')"
new_url="$(printf '%s' "$feed" | sed -n 's/.*"url":"\([^"]*\)".*/\1/p')"
new_build="$(basename "$new_url" | sed 's/\.[^.]*$//' | grep -oE '[0-9a-f]{8}$' || true)"

cur_ver="$(sed -n 's/^_pkgver=\(.*\)$/\1/p' "$PKGBUILD")"
cur_build="$(sed -n 's/^_build=\(.*\)$/\1/p' "$PKGBUILD")"

echo "current:  ${cur_ver} (${cur_build})"
echo "upstream: ${new_ver} (${new_build})"
echo "zip:      ${new_url}"
echo "sha256:   ${new_sha}"

if [[ "$cur_ver" == "$new_ver" && "$cur_build" == "$new_build" ]]; then
    echo "UP TO DATE"
    exit 0
fi

cat <<EOF

UPDATE AVAILABLE — apply to PKGBUILD:
  _pkgver=${new_ver}
  _build=${new_build}
  sha256sums[0]=${new_sha}
  source[0] URL=${new_url}

NOTE: confirm the bundled Electron version in the new ZIP
(Contents/Frameworks/Electron Framework.framework/.../Info.plist ->
CFBundleVersion) and update _electronver + the electron zip sha256 if it
changed. Then regenerate .SRCINFO (makepkg --printsrcinfo > .SRCINFO).
EOF
exit 1
