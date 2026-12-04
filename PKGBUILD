# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=patch-hub-bin
pkgver=0.1.7
pkgrel=1
pkgdesc="TUI for working with Linux kernel patches archived on lore.kernel.org"
arch=('x86_64')
url="https://github.com/kworkflow/patch-hub"
license=('GPL-2.0-only')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/patch-hub-x86_64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('17f8af6fd4526ba3bb0d3fa4a8017e58eef98dfa04894e016d162901a5548214')

package() {
  install -Dm755 "patch-hub-x86_64-unknown-linux-gnu/patch-hub" "${pkgdir}/usr/bin/patch-hub"
  install -Dm644 "patch-hub-x86_64-unknown-linux-gnu/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "patch-hub-x86_64-unknown-linux-gnu/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
