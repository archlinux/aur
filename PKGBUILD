# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rtg
pkgver=0.3.0
pkgrel=1
_srcdir="rtg-${pkgver}"
pkgdesc="Fast, vim-like Telegram TUI client, built on TDLib"
arch=('x86_64' 'aarch64')
url="https://github.com/bercly0b/rtg"
license=('MIT')
depends=('glibc' 'libgcc' 'libc++')
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('ffeb5b690e75b525241b54db661fb18ca03f53d41c32afb210374bb02b310caa')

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
  install -Dm755 "target/release/rtg" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
