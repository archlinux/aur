# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tvk
pkgver=0.10.0
pkgrel=1
_srcdir="TerminalVirtualKeyboard-${pkgver}"
pkgdesc="Terminal virtual keyboard that highlights keys as you press them"
arch=('x86_64' 'aarch64')
url="https://github.com/Arcelyth/TerminalVirtualKeyboard"
license=('MIT')
depends=('glibc' 'libgcc' 'libx11' 'libxtst')
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('8adbb6bf9ca01e8dc7a4cfdc0ea9a592052576f094088e6c9d7a9b51f77ee9f3')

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
  install -Dm755 "target/release/tvk" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -d "${pkgdir}/usr/share/${pkgname}"
  cp -r layouts "${pkgdir}/usr/share/${pkgname}/"
}
