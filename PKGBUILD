# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=norte
pkgver=1.0.0beta.4
pkgrel=1
_tag="v1.0.0-beta.1"
_srcdir="norte-${_tag#v}"
pkgdesc="Two-pane file manager on one Rust core: terminal, native window, CLI and MCP server for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/compilando/norte"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz")
sha256sums=('7babd802456293dfcc2d40e820f95a4de52c73c2d0d5e113ef9b165cbd8ff411')

prepare() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p norte-cli -p norte-tui
}

package() {
  cd "${_srcdir}"
  install -Dm755 "target/release/norte" -t "${pkgdir}/usr/bin"
  install -Dm755 "target/release/ntc" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE-AGPL" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
