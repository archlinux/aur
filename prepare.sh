#!/bin/bash

set -euo pipefail

BUMP=false
[[ "${1:-}" == "--bump" ]] && BUMP=true

# Read current pkgver and pkgrel from the COMMITTED PKGBUILD (not working tree,
# since makepkg -Co modifies PKGBUILD in-place for VCS packages)
CUR_PKGVER=$(git show HEAD:PKGBUILD | grep -E "^pkgver=" | cut -d= -f2)
CUR_PKGREL=$(git show HEAD:PKGBUILD | grep -E "^pkgrel=" | cut -d= -f2)

# Build and regenerate version info (makepkg -Co updates PKGBUILD if version changed)
makepkg -Co

# Read the (potentially updated) pkgver from PKGBUILD
NEW_PKGVER=$(grep -E "^pkgver=" PKGBUILD | cut -d= -f2)

MODIFIED=false

if [[ "$NEW_PKGVER" != "$CUR_PKGVER" ]]; then
  # Upstream version changed — makepkg already updated pkgver, just reset pkgrel
  sed -i "s/^pkgrel=.*/pkgrel=1/" PKGBUILD
  MODIFIED=true
elif $BUMP; then
  # Same version, bump requested — increment pkgrel
  NEW_PKGREL=$((CUR_PKGREL + 1))
  sed -i "s/^pkgrel=.*/pkgrel=${NEW_PKGREL}/" PKGBUILD
  MODIFIED=true
fi

if $MODIFIED; then
  # Regenerate .SRCINFO with updated values
  makepkg --printsrcinfo > .SRCINFO

  # Extract final values for commit message
  FINAL_PKGVER=$(grep -E "^\s*pkgver = " .SRCINFO | cut -d' ' -f3)
  FINAL_PKGREL=$(grep -E "^\s*pkgrel = " .SRCINFO | cut -d' ' -f3)
  MESSAGE="v${FINAL_PKGVER}-${FINAL_PKGREL}"

  git add .SRCINFO PKGBUILD
  git commit -m "$MESSAGE"
  git push origin
  # NOTE: separate lines on purpose — a && chain here would NOT abort under
  # set -e when commit fails (&&-list exemption), silently skipping the bump.
  # mirror to the real AUR only where that remote exists (desktop checkout)
  if git remote | grep -q '^aur$'; then git push aur; fi
else
  echo "No changes needed (same version, no --bump flag)"
fi
