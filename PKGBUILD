# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hotpath
pkgver=0.33.1
pkgrel=1
_srcdir="hotpath-${pkgver}"
pkgdesc="A Rust profiler for CPU, memory, async, SQL, I/O, and lock contention with a live TUI dashboard"
arch=('x86_64' 'aarch64')
url="https://github.com/hotpath-rs/hotpath"
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('de1e7dcde3e78c2ccd3f52e8bffa200f6c9ce5bb34938a4cc5c27a15c368cede')

prepare() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p hotpath --features tui --bins
}

package() {
  cd "${_srcdir}"
  install -Dm755 "target/release/hotpath" -t "${pkgdir}/usr/bin"
  install -Dm755 "target/release/hotpath-samply" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
