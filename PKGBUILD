# Maintainer: Dimariqe <dimariqe at gmail dot com>
#
# AUR package `torcp`: builds a release from its sources. pkgver and the checksum are set by
# .github/workflows/aur.yml when a release is published.

pkgname=torcp
pkgver=0.1.0
pkgrel=1
pkgdesc='Control panel for the Tor client: bridges, relays, circuits and exit proxies'
arch=('x86_64' 'aarch64')
url='https://github.com/auf-gg/torcp'
license=('MIT')
depends=(
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'tor'
  'wayland'
)
makedepends=('cargo')
optdepends=(
  'obfs4proxy: obfs4 bridges'
  'snowflake-pt-client: snowflake bridges'
  'xdg-utils: open folders and links'
)
options=('!lto' '!debug')  # the cargo profile has its own LTO; ring does not link with makepkg's
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('a30ce6f47b2d5b44412ff9a8a1ac8f69750c7d333b8000c03362a5d1ad447045')

prepare() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --release --frozen --bin torcp
}

check() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --release --frozen --package tcp-core
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 target/release/torcp "${pkgdir}/usr/bin/torcp"
  install -Dm644 dist/torcp.desktop "${pkgdir}/usr/share/applications/torcp.desktop"
  local icons=crates/tcp-gui/assets/icons
  install -Dm644 $icons/shield.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/torcp.svg"
  install -Dm644 $icons/shield-running.png "${pkgdir}/usr/share/icons/hicolor/64x64/apps/torcp.png"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
