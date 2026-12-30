#!/bin/bash

# Moves the package to Superwhisper's newest stable version, builds it, and shows what changed
# in Superwhisper since the version it had. It commits nothing and pushes nothing.
#   ./update.sh

BASE=https://tux.superwhisper.com
STATE="Nothing was changed."

die() {
  echo "$*. ${STATE}" >&2
  exit 1
}

cd "$(dirname "$(readlink -f "$0")")" || exit 1
for TOOL in curl jq minisign makepkg vercmp bsdtar git; do
  command -v "${TOOL}" > /dev/null || die "${TOOL} is not installed"
done

# what the PKGBUILD's array or variable $1 holds
pkgbuild() {
  bash -c '. ./PKGBUILD; declare -n V=$1; printf "%s\n" "${V[@]}"' _ "$1"
}

# puts the download $1 aside, so that the next run gets it again
reject() {
  mv "$1" "$1.part"
  mv "$1.minisig" "$1.minisig.part"
  die "$1: $2"
}

# downloads version $1 for $2 and its signature, unless they are here, and checks them
fetch() {
  local NAME="superwhisper-omarchy-$2-$1.tar.zst" FILE COMMENT TARGET
  for FILE in "${NAME}" "${NAME}.minisig"; do
    if [[ ! -e ${FILE} ]]; then
      echo "getting ${FILE}"
      curl -fsSL -o "${FILE}.part" "${BASE}/$2/v$1/${FILE}" || die "could not download ${FILE}"
      mv "${FILE}.part" "${FILE}" || exit 1
    fi
  done
  COMMENT=$(minisign -QVm "${NAME}" -P "${KEY}") || reject "${NAME}" "the signature is wrong"
  # the signed comment names the version, so an old archive can't pass for a new one
  [[ ${COMMENT} == "superwhisper-linux $1 "* ]] || reject "${NAME}" "it's signed as '${COMMENT}'"
  # it doesn't name the architecture
  TARGET=$(bsdtar -xOf "${NAME}" "${NAME%.tar.zst}/app/BUILD_INFO.json" | jq -r .target)
  [[ ${TARGET} == "$2-"* ]] || reject "${NAME}" "it's built for '${TARGET}'"
}

# the committed version, so that a run after one that failed goes through everything again
OLD=$(git show HEAD:PKGBUILD | sed -n 's/^pkgver=//p')
KEY=$(pkgbuild _release_key)
STABLE=$(curl -fsSL "${BASE}/stable.json") || die "could not read ${BASE}/stable.json"
jq -e '.schema == 1 and .channel == "stable"' <<< "${STABLE}" > /dev/null || die "stable.json isn't the list this knows"
NEW=$(jq -r .version <<< "${STABLE}")
# it goes into the PKGBUILD, which is a script
[[ ${NEW} =~ ^[0-9]+(\.[0-9]+)+$ ]] || die "stable.json has a version this can't handle: ${NEW}"
case $(vercmp "${NEW}" "${OLD}") in
  0)
    echo "nothing to do: ${OLD} is the newest version"
    exit 0
    ;;
  -1)
    die "did they take ${OLD} back? The newest version is ${NEW}"
    ;;
esac
echo "${OLD} -> ${NEW}"

EDITS=(-e "s/^pkgver=.*/pkgver=${NEW}/" -e "s/^pkgrel=.*/pkgrel=1/")
for ARCH in x86_64 aarch64; do
  fetch "${NEW}" "${ARCH}"
  FILE="superwhisper-omarchy-${ARCH}-${NEW}.tar.zst"
  mapfile -t OLD_SUMS < <(pkgbuild "sha256sums_${ARCH}")
  SUM=$(sha256sum < "${FILE}")
  SIG_SUM=$(sha256sum < "${FILE}.minisig")
  [[ ${SUM%% *} == "$(jq -r ".artifacts.${ARCH}.sha256" <<< "${STABLE}")" ]] || reject "${FILE}" "it's not the file stable.json names"
  EDITS+=(-e "s/${OLD_SUMS[0]}/${SUM%% *}/" -e "s/${OLD_SUMS[1]}/${SIG_SUM%% *}/")
done
STATE="The PKGBUILD is at ${NEW}, but this isn't done: run it again after a fix."
sed -i "${EDITS[@]}" PKGBUILD || exit 1

# --nodeps: packing it needs none of what running it needs. The three folders are set because a
# makepkg.conf can move them.
BUILDDIR=${PWD} SRCDEST=${PWD} PKGDEST=${PWD} makepkg --force --cleanbuild --nodeps || die "it doesn't build"
makepkg --printsrcinfo > .SRCINFO.part || die "could not make .SRCINFO"
mv .SRCINFO.part .SRCINFO || exit 1

ARCH=$(uname -m)
diff -r --no-dereference "src/superwhisper-omarchy-${ARCH}-${NEW}/app" pkg/superwhisper/opt/superwhisper || die "the package changes Superwhisper's own files"

fetch "${OLD}" "${ARCH}"
mkdir -p src/old || exit 1
bsdtar -xf "superwhisper-omarchy-${ARCH}-${OLD}.tar.zst" -C src/old || exit 1
BEFORE="src/old/superwhisper-omarchy-${ARCH}-${OLD}"
AFTER="src/superwhisper-omarchy-${ARCH}-${NEW}"
echo
echo "== What changed in Superwhisper =="
[[ -d ${BEFORE} ]] || die "the archive of ${OLD} holds no ${BEFORE##*/}"
git --no-pager diff --no-index --stat=120 "${BEFORE}" "${AFTER}"
echo
echo "== What the package follows by hand: the installer, its dependencies and the desktop files =="
SAME=1
for FILE in install.sh uninstall.sh dependencies.sh app/run.sh app/assets/desktop app/assets/fcitx5; do
  diff -ruN --no-dereference --color=auto "${BEFORE}/${FILE}" "${AFTER}/${FILE}"
  case $? in
    0) ;;
    1) SAME=0 ;;
    *) die "could not compare ${FILE}" ;;
  esac
done
[[ ${SAME} -eq 1 ]] && echo "no change"
echo
./validate.sh || die "it breaks a rule"
echo
echo "The package is at ${NEW}. Read the changes above before it goes out. All of them:"
echo "  git diff --no-index ${BEFORE} ${AFTER}"
echo "Try it:"
echo "  sudo pacman -U superwhisper-${NEW}-1-${ARCH}.pkg.tar.zst"
