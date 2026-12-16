# Maintainer: mdmrk <mariodavo.20@gmail.com>

pkgname=cineo-git
pkgver=1.13.3.r11.ge128931
pkgrel=1
pkgdesc="Native media center for Stremio-protocol addons (development version)"
arch=('x86_64')
url="https://github.com/mdmrk/cineo"
license=('MIT' 'LGPL-2.1-or-later' 'Apache-2.0' 'BSD-2-Clause' 'FTL' 'ISC' 'MPL-1.1' 'OFL-1.1' 'Zlib')
depends=(
  'alsa-lib'
  'fontconfig'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'
  'libpulse'
  'libva'
)
makedepends=(
  'cargo'
  'git'
  'hwdata'
  'jq'
  'nasm'
  'python'
)
optdepends=(
  'pipewire-alsa: audio through PipeWire'
  'xdg-utils: open stremio:// and cineo:// links'
)
provides=("cineo=$pkgver")
conflicts=('cineo')
options=('!lto' '!debug')
source=(
  "git+$url.git"
  'cineo.desktop'
)
sha256sums=(
  'SKIP'
  '43c5ee6450e42cc7b7d79dece751bbc8400b7720b7fb8a7537ee8e01c370b460'
)

pkgver() {
  cd cineo
  git describe --long --tags --abbrev=7 --match 'v*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd cineo
  cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
  cd cineo
  export CARGO_TARGET_DIR=target
  cargo build --release --frozen
}

check() {
  cd cineo
  target/release/cineo --version
}

package() {
  cd cineo
  local _iconflow
  _iconflow=$(cargo metadata --format-version 1 --frozen |
    jq -r 'first(.packages[] | select(.name == "iconflow") | .manifest_path)')
  install -Dm755 target/release/cineo "$pkgdir/usr/bin/cineo"
  install -Dm644 crates/cineo-desktop/assets/brand/icon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/cineo.png"
  install -Dm644 "$srcdir/cineo.desktop" "$pkgdir/usr/share/applications/cineo.desktop"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
    LICENSE \
    crates/cineo-desktop/assets/fonts/*-OFL.txt \
    "${_iconflow%/*}/THIRD_PARTY_LICENSES_FONTS.md" \
    target/libmpv/x86_64-unknown-linux-gnu/licenses/*
}
