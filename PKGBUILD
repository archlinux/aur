# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tackler
pkgver=26.10.1
pkgrel=1
pkgdesc="Plain text accounting engine with native Git support"
arch=('x86_64' 'aarch64')
url="https://github.com/tackler-ng/tackler"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('0f37579adede3976789b4d0d15ed6476697469e6131e1ea961a0371a161fd92e')

prepare() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --package tackler
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 "target/release/tackler" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" "NOTICE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.adoc" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
