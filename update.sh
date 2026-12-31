#!/usr/bin/env bash
# Check upstream for a new RIFT release, test-build it, check its dependencies and commit the bump.
# Never pushes. Sends desktop notifications when not run from a terminal.
set -euo pipefail

cd "$(dirname "$(readlink -f "$0")")"

pkgname=rift-bin
base_url=https://riftforeve.online/download
aur_url=https://aur.archlinux.org/rift-bin.git
undeclared_ok=(cairo dbus gdk-pixbuf2 glib2 gtk2 gtk3 systemd-libs libopenblas_nolapack.so.0)

error=
work=$(mktemp -d "/var/tmp/${pkgname}.XXXXXX")

notify() {
  echo "$1: $2"
  [[ -t 1 ]] || notify-send -a "$pkgname" "$1" "$2" || true
}

die() {
  error=$1
  exit 1
}

on_exit() {
  local rc=$?
  rm -rf "${work:?}"
  ((rc == 0)) || notify "${pkgname} update failed" "${error:-see journalctl --user -u rift-bin-update}"
}
trap on_exit EXIT

srcinfo() {
  awk -v key="$1" '$1 == key { sub(/[<>=:].*/, "", $3); print $3 }' "$work/.SRCINFO" | sort -u
}

linked_sonames() {
  local files
  mapfile -t files < <(cd "$work" && find "pkg/${pkgname}/usr" jars -type f \
    \( -name '*.so' -o -name '*.so.*' -o -path '*/bin/*' \) | grep -viE '/[^/]*(sunos|bsd|android|musl)[^/]*/')
  (cd "$work" && awk -v runtime="pkg/${pkgname}/usr" '
    function group(path, p) { split(path, p, "/"); return p[1] "/" p[2] "/" p[3] }
    NR == FNR            { n = split($0, p, "/"); bundled[group($0), p[n]]; next }
    /^File: /            { current = group($2); next }
    /^ *Machine:/        { x86 = /X86-64/ }
    x86 && /\(NEEDED\)/  { gsub(/[][]/, "", $NF); if (!((current, $NF) in bundled || (runtime, $NF) in bundled)) print $NF }
  ' <(printf '%s\n' "${files[@]}") <(readelf -hdW "${files[@]}" 2>/dev/null)) | sort -u
}

linked_packages() {
  local soname
  while read -r soname; do
    pacman -Qqo "/usr/lib/${soname}" 2>/dev/null || echo "$soname"
  done < <(linked_sonames) | sort -u
}

# --- Compare versions ---
packages=$(curl -fsSL --retry 8 --retry-all-errors --retry-max-time 300 "${base_url}/debian/Packages")
field() { awk -v key="$1:" '$1 == key { print $2; exit }' <<<"$packages"; }

[[ $(grep -c '^Package:' <<<"$packages") == 1 ]] || die "expected one package in the upstream index"
latest_ver=$(field Version)
sha256=$(field SHA256)
[[ $latest_ver =~ ^[0-9]+(\.[0-9]+)+$ ]] || die "unexpected upstream version: ${latest_ver}"
[[ $sha256 =~ ^[0-9a-f]{64}$ ]] || die "unexpected upstream checksum: ${sha256}"
[[ $(field Filename) == "debian/rift_${latest_ver}_amd64.deb" ]] || die "unexpected upstream file: $(field Filename)"

current_ver=$(sed -n 's/^pkgver=//p' PKGBUILD)
current_rel=$(sed -n 's/^pkgrel=//p' PKGBUILD)
echo "Packaged: ${current_ver}-${current_rel}, upstream: ${latest_ver}"

if (($(vercmp "$latest_ver" "$current_ver") <= 0)); then
  unpushed=$(git rev-list --count origin/master..HEAD)
  if ((unpushed > 0)); then
    notify "${pkgname} ${current_ver}-${current_rel} is not pushed" "${unpushed} local commit(s) waiting"
  else
    echo "Already up to date."
  fi
  exit 0
fi

# --- Check the clone ---
[[ $(git branch --show-current) == master ]] || die "the clone is not on master"
[[ -z $(git status --porcelain -- PKGBUILD .SRCINFO) ]] || die "PKGBUILD or .SRCINFO has uncommitted changes"
aur_head=$(git ls-remote "$aur_url" refs/heads/master | cut -f1)
git merge-base --is-ancestor "$aur_head" HEAD 2>/dev/null || die "the AUR has commits this clone lacks, pull first"

# --- Build ---
sed -e "s/^pkgver=.*/pkgver=${latest_ver}/" \
  -e "s/^pkgrel=.*/pkgrel=1/" \
  -e "s|^source=.*|source=(\"${base_url}/debian/rift_${latest_ver}_amd64.deb\")|" \
  -e "s/^sha256sums=.*/sha256sums=('${sha256}')/" PKGBUILD >"$work/PKGBUILD"
(cd "$work" && makepkg --printsrcinfo >.SRCINFO)
(cd "$work" && PKGEXT=.pkg.tar makepkg --nodeps --noconfirm) || die "${latest_ver} does not build"

# --- Check dependencies ---
mkdir "$work/jars"
while IFS= read -r -d '' jar; do
  names=$(bsdtar -tf "$jar")
  [[ $names != *.so* ]] || bsdtar -xf "$jar" -C "$work/jars" --include '*.so*'
done < <(find "$work/pkg/${pkgname}/usr" -name '*.jar' -print0)

linked=$(linked_packages)
[[ -n $linked ]] || die "found no linked libraries in ${latest_ver}"
missing=$(comm -23 <(echo "$linked") <({ srcinfo depends; srcinfo optdepends; printf '%s\n' "${undeclared_ok[@]}"; } | sort -u))
unused=$(comm -13 <(echo "$linked") <(srcinfo depends))
[[ -z $missing ]] || die "${latest_ver} links to undeclared dependencies: ${missing//$'\n'/, }"

# --- Commit ---
cp "$work/PKGBUILD" "$work/.SRCINFO" .
git commit -q -m "update to ${latest_ver}-1" -- PKGBUILD .SRCINFO
notify "${pkgname} ${latest_ver}-1 is ready to push" "Built and committed.${unused:+ No longer linked: ${unused//$'\n'/, }}"
