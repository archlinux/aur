# Maintainer: levinion <https://github.com/levinion>
pkgname=stor
pkgver=0.6.0
pkgrel=1
pkgdesc="A simpler GNU Stow alternative in Rust"
arch=('x86_64' 'aarch64')
url='https://github.com/levinion/stor'
license=('GPL-3.0-only')
conflicts=('stor-bin' 'stor-git')
makedepends=('cargo')
source=("stor-${pkgver}.tar.gz::https://github.com/levinion/stor/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('1ad885c7df174f882cfd048d88479330a110a9b8d6648d3e8474bfaa4874d540')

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
