# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ytkew
pkgver=0.1.0
pkgrel=1
_srcdir="ytkew-${pkgver}"
pkgdesc="YouTube Music player for the terminal, modeled on kew"
arch=('x86_64' 'aarch64')
url="https://github.com/dtDhruv/ytkew"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'mpv' 'yt-dlp')
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('a3816e65fcfdb6f53dfe471d8ef822ee233981ba7d89aa2f5ca8e9d7d4e4143c')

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
  install -Dm755 "target/release/ytkew" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "ytkew.desktop" -t "${pkgdir}/usr/share/applications"
}
