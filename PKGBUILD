# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pixtuoid-tui
pkgver=0.24.0
pkgrel=1
_srcdir="pixtuoid-${pkgver}"
pkgdesc="Live pixel-art office for AI coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/IvanWng97/pixtuoid"
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('8b761c22c4639e53e0df3c439bc8c0d8e42e0bd1b78154df3eede7348bb67d6b')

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
  install -Dm755 "target/release/pixtuoid-hook" -t "${pkgdir}/usr/bin"
  install -Dm755 "target/release/pixtuoid" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
