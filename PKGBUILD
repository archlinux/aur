# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=spoify
pkgver=0.2.10
pkgrel=1
_srcdir="spoify-${pkgver}"
pkgdesc="Spotify client for the terminal (playback needs Spotify Premium)"
arch=('x86_64' 'aarch64')
url="https://github.com/slyeet03/spoify"
license=('MIT')
depends=('glibc' 'libgcc' 'openssl-3')
makedepends=('cargo' 'pkgconf')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('f5b6e8e452af967c2bf5a779b7b56e8db577a7b44618f70b770f6db2fe4c12e9')

prepare() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export PKG_CONFIG_PATH=/usr/lib/openssl-3/pkgconfig
  cargo build --frozen --release
}

check() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  export PKG_CONFIG_PATH=/usr/lib/openssl-3/pkgconfig
  cargo test --frozen
}

package() {
  cd "${_srcdir}"
  install -Dm755 "target/release/spoify" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
