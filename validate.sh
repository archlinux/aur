#!/bin/bash

# Checks the rules in CLAUDE.md and what the AUR asks of every commit.
#   ./validate.sh

FAILED=0
fail() {
  echo "FAIL: $*"
  FAILED=1
}

# file $1 has a line that matches $2
has() {
  grep -qE -- "$2" "$1"
}

# what the PKGBUILD's array or variable $1 holds
pkgbuild() {
  bash -c '. ./PKGBUILD; declare -n V=$1; printf "%s\n" "${V[@]}"' _ "$1"
}

cd "$(dirname "$(readlink -f "$0")")" || exit 1

for FILE in PKGBUILD superwhisper.install update.sh validate.sh; do
  bash -n "${FILE}" || fail "${FILE} doesn't parse"
done
sh -n superwhisper.sh || fail "superwhisper.sh doesn't parse"

# the name
[[ $(pkgbuild pkgname) == superwhisper ]] || fail "the package is called superwhisper, without -bin"
[[ $(pkgbuild conflicts) == superwhisper-bin ]] || fail "it conflicts with Omarchy's superwhisper-bin"

# what it installs
# shellcheck disable=SC2016 # the PKGBUILD's own text
has PKGBUILD '^  minisign -Vm "\$_bundle\.tar\.zst" -P "\$_release_key"$' || fail "prepare() checks the signature"
has superwhisper.sh '^export SUPERWHISPER_UPDATE_DISABLED=1$' || fail "the launcher turns the app's own updater off"
has superwhisper.service '^ExecStart=/usr/bin/superwhisper ' || fail "the service starts the launcher"
[[ $(grep -cE "'Exec=superwhisper " PKGBUILD) == 2 ]] || fail "both desktop files start the launcher"
has PKGBUILD '\.wants|user-preset' && fail "the package doesn't turn its service on"
# outside the quoted text, there's nothing but the hooks
sed "/^  cat <<'MSG'\$/,/^MSG\$/d" superwhisper.install | grep -vxE 'post_(install|upgrade|remove)\(\) \{|\}|' && fail "the install messages only print"
[[ $(pkgbuild source | xargs) == "superwhisper.sh superwhisper.service" ]] || fail "of our own files, the package holds only the launcher and the service"
has PKGBUILD 'pkgdir/etc' && fail "the package holds no configuration"

# what it tells people
has PKGBUILD '^# Unofficial: ' || fail "the PKGBUILD says that the package is unofficial"
has superwhisper.install '^==> This package is unofficial\.' || fail "the install message says that the package is unofficial"
has LICENSE '^THE SOFTWARE IS PROVIDED .AS IS.' || fail "LICENSE holds the 0BSD text"

# the files that say the same thing
mapfile -t FILES < <(pkgbuild source)
mapfile -t SUMS < <(pkgbuild sha256sums)
for I in "${!FILES[@]}"; do
  sha256sum --check --status <<< "${SUMS[I]}  ${FILES[I]}" || fail "the PKGBUILD has another checksum for ${FILES[I]}"
done
diff <(makepkg --printsrcinfo) .SRCINFO || fail ".SRCINFO is behind the PKGBUILD: makepkg --printsrcinfo > .SRCINFO"

# everything here is public, and the AUR never lets a commit be taken back
while read -r COMMIT; do
  git cat-file -e "${COMMIT}:PKGBUILD" 2> /dev/null || fail "the AUR refuses ${COMMIT:0:9}: it has no PKGBUILD"
  [[ -z $(git ls-tree -d --name-only "${COMMIT}") ]] || fail "the AUR refuses ${COMMIT:0:9}: it has a subfolder"
done < <(git rev-list HEAD)
for ADDRESS in $(git log --format='%ae%n%ce' | sort -u); do
  [[ ${ADDRESS} == *@*.* ]] || fail "a commit is by ${ADDRESS}, which is no address"
done
PRIVATE='/home/|/srv/|claude\.ai/'
mapfile -t COMMITS < <(git rev-list HEAD)
{ git grep -nE "${PRIVATE}" -- ':!validate.sh'
  git grep -nE "${PRIVATE}" "${COMMITS[@]}" -- ':!validate.sh'
  git log --format=%B | grep -E "${PRIVATE}"
} | grep . && fail "a private path or link is public"

[[ ${FAILED} -eq 0 ]] && echo "all rules hold"
exit "${FAILED}"
