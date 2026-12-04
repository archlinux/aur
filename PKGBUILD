# Maintainer: Yash Patil <yashpatil.pvt@gmail.com>
pkgname=memtemp
pkgver=0.1.1
pkgrel=1
pkgdesc="A btop-style Linux system monitor TUI with dedicated dashboards"
arch=('x86_64')
url="https://github.com/Real-Yash/memtemp"
license=('MIT')
depends=('gcc-libs')
makedepends=('cargo')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
# Update after pushing the v${pkgver} tag: run `updpkgsums` in this directory.
sha256sums=('9bd2c60b513b47083af7e5269ad15b72dc8695100a0341405e1920c76d48931e')

prepare() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 "target/release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
