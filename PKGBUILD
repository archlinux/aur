# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=jiggy
pkgver=2.0.1
pkgrel=1
pkgdesc="Minimalistic mouse jiggler"
arch=('x86_64' 'aarch64')
url="https://github.com/0xdea/jiggy"
license=('MIT')
depends=('glibc' 'libgcc' 'xdotool')
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('ef6deced3bc492dcf3bdbeb7673312670b7ef5410ec319334417458ece0bcb29')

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

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 "target/release/${pkgname}" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
