# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=termlens
pkgver=0.11.16
pkgrel=1
_srcdir="termlens-${pkgver}"
pkgdesc="End-to-end testing for CLI and TUI apps with real PTYs and screen snapshots"
arch=('x86_64' 'aarch64')
url="https://github.com/vyncint/termlens"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('ac21600129db51ab39808255148f035bf3b263119e8aa566d7cb681cb3a98931')

prepare() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p termlens-cli
}

check() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen -p termlens-cli
}

package() {
  cd "${_srcdir}"
  install -Dm755 "target/release/termlens" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
