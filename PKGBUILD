# Maintainer: XIAYM <xiaym123@qq.com>
# Repackages the official x86_64 Debian release packages as one Arch package.
# The Debian APT metadata is verified through its signed InRelease chain:
# pinned key fingerprint -> InRelease signature -> Packages hash -> .deb hashes.

pkgname=droidloom-full-bin
pkgver=0.1.0
pkgrel=67
arch=(x86_64)
url='https://github.com/denialwm/droidloom'
pkgdesc='An unofficial repackaged droidloom runtime, android image, base and gapps.'
license=(GPL-3.0-or-later LicenseRef-Android LicenseRef-Mesa LicenseRef-Google MIT Apache-2.0)
options=(!strip !debug !lto !purge)

_runtime_version='0.1.0-67'
_image_version='0.1.0-67'
_base_version='0.1.0-65'
_gapps_version='4.9.20260513-65'
_release='https://github.com/denialwm/droidloom/releases/download/packages'
_deb_runtime="droidloom-runtime_${_runtime_version}_amd64.deb"
_deb_image="droidloom-image_${_image_version}_amd64.deb"
_deb_base="droidloom-base_${_base_version}_amd64.deb"
_deb_gapps="droidloom-gapps_${_gapps_version}_amd64.deb"

source=(
  "denial-repo-key.key::https://denialwm.github.io/denial/denial-repo-key.asc"
  "InRelease::$_release/InRelease"
  "Packages::$_release/Packages"
  "$_deb_runtime::$_release/$_deb_runtime"
  "$_deb_image::$_release/$_deb_image"
  "$_deb_base::$_release/$_deb_base"
  "$_deb_gapps::$_release/$_deb_gapps"
)
noextract=(
  denial-repo-key.key
  InRelease
  Packages
  "$_deb_runtime"
  "$_deb_image"
  "$_deb_base"
  "$_deb_gapps"
)
sha256sums=(
  '1b388fda64771cdc2b02695b1d418d354d5afe6bc001d69816f1c4ec43bc4b9c'
  '22ca8bfda606756607d2fc1bb691e65d366032e6d248727a1d81446d08251a69'
  '2beeca5fb70ed9ee9b1881fa417029fe8ac16deea82bd82dc0b9644adff4b7b3'
  '469bf0826e01c4dc78e97d795e598dcd8730d942c452fa44db946878f9e1bb93'
  '2dc35d173e362135eb9d7a3cd02fafa5d0269fb82a2257944f4c85b2649d0c2b'
  '506cb00d0143543eeca1de68c0f068c4bbd85ed71380f8e2e04312336b5f4c46'
  'c82a8c07fb333cbbdc0c5d3f1ea233a3e91dc5cb24c58cd34f155a9ec3e3ff09'
)

depends=(
  glibc gcc-libs mesa libdrm wayland libxkbcommon libpipewire pipewire
  systemd polkit util-linux e2fsprogs iproute2 nftables iptables
  android-tools vulkan-icd-loader tar zstd
)
optdepends=('wireplumber: automatic host audio routing (or another PipeWire session manager)')
provides=('droidloom-runtime' 'droidloom-image' 'droidloom-base' 'droidloom-gapps')
conflicts=('droidloom-runtime' 'droidloom-image' 'droidloom-base' 'droidloom-gapps')
replaces=('droidloom-runtime' 'droidloom-image' 'droidloom-base' 'droidloom-gapps')
makedepends=(gnupg libarchive zstd)

_expected_key_fingerprint='AE4108FA5E91E26BE0EE331E0F5B3AD16E023091'

_verify_release() {
  local gnupg fpr expected actual status
  gnupg=$(mktemp -d "$srcdir/.gnupg.XXXXXX") || return 1
  chmod 700 -- "$gnupg"

  fpr=$(gpg --homedir "$gnupg" --batch --with-colons --show-keys \
    "$srcdir/denial-repo-key.key" | awk -F: '$1 == "fpr" { print $10; exit }')
  if [[ $fpr != "$_expected_key_fingerprint" ]]; then
    printf 'Unexpected repository signing key fingerprint: %s\n' "$fpr" >&2
    rm -rf -- "$gnupg"
    return 1
  fi

  if ! gpg --homedir "$gnupg" --batch --quiet --import \
    "$srcdir/denial-repo-key.key"; then
    rm -rf -- "$gnupg"
    return 1
  fi
  if ! status=$(gpg --homedir "$gnupg" --batch --status-fd=1 \
    --verify "$srcdir/InRelease" 2>/dev/null); then
    printf 'InRelease signature verification failed\n' >&2
    rm -rf -- "$gnupg"
    return 1
  fi
  rm -rf -- "$gnupg"
  if ! grep -q '^\[GNUPG:\] GOODSIG ' <<<"$status"; then
    printf 'InRelease signature is not valid\n' >&2
    return 1
  fi

  expected=$(awk '$3 == "Packages" && length($1) == 64 { print $1; exit }' \
    "$srcdir/InRelease")
  actual=$(sha256sum -- "$srcdir/Packages")
  actual=${actual%% *}
  if [[ -z $expected || $actual != "$expected" ]]; then
    printf 'Packages checksum does not match InRelease\n' >&2
    return 1
  fi
}

_verify_deb() {
  local file=$1 expected actual
  expected=$(awk -v file="$file" 'BEGIN { RS = ""; FS = "\n" } {
    fn = ""; sha = ""
    for (i = 1; i <= NF; i++) {
      if ($i ~ /^Filename: /) fn = substr($i, 11)
      else if ($i ~ /^SHA256: /) sha = substr($i, 9)
    }
    if (fn == file) { print sha; exit }
  }' "$srcdir/Packages")
  actual=$(sha256sum -- "$srcdir/$file")
  actual=${actual%% *}
  if [[ -z $expected || $actual != "$expected" ]]; then
    printf 'Signed Packages checksum mismatch for %s\n' "$file" >&2
    return 1
  fi
}

_extract_deb() {
  (set -o pipefail; bsdtar -xOf "$1" data.tar.zst | bsdtar -xf - -C "$pkgdir")
}

prepare() {
  _verify_release || return 1
  local deb
  for deb in "$_deb_runtime" "$_deb_image" "$_deb_base" "$_deb_gapps"; do
    _verify_deb "$deb" || return 1
  done
}

package() {
  local deb
  for deb in "$_deb_runtime" "$_deb_image" "$_deb_base" "$_deb_gapps"; do
    _extract_deb "$srcdir/$deb" || return 1
  done

  install -d "$pkgdir/usr/share/libalpm/hooks"

  cat > "$pkgdir/usr/share/libalpm/hooks/60-droidloom-full-bin-remove.hook" <<'EOF'
[Trigger]
Operation = Remove
Type = Package
Target = droidloom-full-bin

[Action]
Description = Stopping Droidloom and removing its desktop integration; retaining Android data...
When = PreTransaction
Exec = /usr/lib/droidloom/droidloom-package-helper before-remove
AbortOnFail
EOF

  cat > "$pkgdir/usr/share/libalpm/hooks/60-droidloom-full-bin-upgrade.hook" <<'EOF'
[Trigger]
Operation = Upgrade
Type = Package
Target = droidloom-full-bin

[Action]
Description = Stopping Droidloom before replacing its runtime and Android images...
When = PreTransaction
Exec = /usr/lib/droidloom/droidloom-package-helper before-upgrade
AbortOnFail
EOF

  cat > "$pkgdir/usr/share/libalpm/hooks/90-droidloom-full-bin-installed.hook" <<'EOF'
[Trigger]
Operation = Install
Operation = Upgrade
Type = Package
Target = droidloom-full-bin

[Action]
Description = Updating Droidloom package configuration...
When = PostTransaction
Exec = /usr/lib/droidloom/droidloom-package-helper after-install
EOF

  chmod 644 \
    "$pkgdir/usr/share/libalpm/hooks/60-droidloom-full-bin-remove.hook" \
    "$pkgdir/usr/share/libalpm/hooks/60-droidloom-full-bin-upgrade.hook" \
    "$pkgdir/usr/share/libalpm/hooks/90-droidloom-full-bin-installed.hook"
}
