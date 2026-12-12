# Maintainer: levinion <https://github.com/levinion>
pkgname=stor
pkgver=0.5.0
pkgrel=1
pkgdesc="A simpler GNU Stow alternative in Rust"
arch=('x86_64' 'aarch64')
url='https://github.com/levinion/stor'
license=('GPL-3.0-only')
conflicts=('stor-bin' 'stor-git')
makedepends=('cargo')
source=("stor-${pkgver}.tar.gz::https://github.com/levinion/stor/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('4d261d2675658d1778d83e0f501881c217f2610f3a33dc11b5e7ecc5b1701986')

build() {
  cd "${srcdir}/stor-${pkgver}" && cargo build --release --locked
}

package() {
  install -Dm755 "${srcdir}/stor-${pkgver}/target/release/stor" \
    "${pkgdir}/usr/bin/stor"
  install -Dm644 "${srcdir}/stor-${pkgver}/completions/zsh/_stor" \
    "${pkgdir}/usr/share/zsh/site-functions/_stor"
  install -Dm644 "${srcdir}/stor-${pkgver}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
