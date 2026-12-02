# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=clgrade
pkgver=0.3.0
pkgrel=1
_srcdir="clgrade-${pkgver}"
pkgdesc="Terminal tool for color grading images"
arch=('x86_64' 'aarch64')
url="https://github.com/Cladamos/clgrade"
license=('MIT')
depends=('glibc' 'libgcc' 'chafa')
makedepends=('cargo' 'pkgconf')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('02d2f53fdac6e93ff890688b19eed3e8c33824db1e3d76e1f0201cf80829405c')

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

check() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen
}

package() {
  cd "${_srcdir}"
  install -Dm755 "target/release/clgrade" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
