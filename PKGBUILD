# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=purr-adb
pkgver=3.0.0
pkgrel=1
pkgdesc="Terminal UI for viewing and searching Android logcat output"
arch=('x86_64' 'aarch64')
url="https://github.com/google/purr"
license=('Apache-2.0')
depends=('android-tools' 'glibc' 'libgcc')
makedepends=('cargo')
conflicts=('purr')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('ef6419209cffde466925cc8610a07a473460b99e8bba59e7d11a6bc21c26449e')

prepare() {
  cd "purr-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "purr-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "purr-${pkgver}"
  install -Dm755 target/release/purr -t "${pkgdir}/usr/bin"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 README.md CHANGELOG.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}
