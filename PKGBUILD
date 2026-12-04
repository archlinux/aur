# Maintainer: Yash Patil <yashpatil.pvt@gmail.com>
pkgname=memtemp
pkgver=0.1.2
pkgrel=1
pkgdesc="A btop-style Linux system monitor TUI with dedicated dashboards"
arch=('x86_64')
url="https://github.com/Real-Yash/memtemp"
license=('MIT')
depends=('gcc-libs')
makedepends=('cargo')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
# Update after pushing the v${pkgver} tag: run `updpkgsums` in this directory.
sha256sums=('7db06f2d246766907489a1b24bc98ce6978aa895c05e7a377a7bb9005acf0819')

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
