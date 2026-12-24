# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=red-table
pkgver=0.11.0
pkgrel=1
_srcdir="red-table-${pkgver}"
pkgdesc="A keyboard-driven terminal image browser for inspecting, comparing, and selecting photos"
arch=('x86_64' 'aarch64')
url="https://github.com/volker-schukai/red-table"
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('4dc2369152698a078cd055448ddb00db9fdfac8c37e43d35b12393164dc4f22a')

prepare() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "${_srcdir}"
  install -Dm755 "target/release/red-table" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
