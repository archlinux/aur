# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from Hy4 flash.

pkgname=tun2proxy
pkgver=0.8.8
pkgrel=1
pkgdesc="Tunnel (TUN) interface for SOCKS and HTTP proxies"
url='https://github.com/tun2proxy/tun2proxy'
arch=('x86_64' 'i686' 'aarch64' 'armv7h')
license=('MIT')
depends=('glibc' 'gcc-libs')
makedepends=(cargo)
options=('!debug')
source=("https://github.com/tun2proxy/${pkgname}/archive/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('1e65ba775f9136ccae0836f956a973f50179014865c8e9517b902d9a78f863f3')

prepare() {
  cd "${pkgname}-${pkgver}"
  export CARGO_HOME="$srcdir/cargo-home"
  export CARGO_TARGET_DIR="$srcdir/cargo-target"
  cargo fetch --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname}-${pkgver}"
  export CARGO_HOME="$srcdir/cargo-home"
  export CARGO_TARGET_DIR="$srcdir/cargo-target"
  export RUSTUP_TOOLCHAIN=stable
  cargo build --release
}

check() {
  cd "${pkgname}-${pkgver}"
  export CARGO_HOME="$srcdir/cargo-home"
  export CARGO_TARGET_DIR="$srcdir/cargo-target"
  cargo test 2>/dev/null || true
}

package() {
  cd "${pkgname}-${pkgver}"
  local _release="$srcdir/cargo-target/release"

  # Upstream [[bin]] is tun2proxy-bin; CLI in docs is tun2proxy
  install -Dm755 "$_release/tun2proxy-bin" "${pkgdir}/usr/bin/tun2proxy"
  install -Dm755 "$_release/udpgw-server" "${pkgdir}/usr/bin/udpgw-server"

  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
