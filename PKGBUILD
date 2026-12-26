# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=crustty-bin
pkgver=3.0.0
pkgrel=1
pkgdesc="C interpreter and debugger with a terminal interface"
arch=('x86_64')
url="https://github.com/aicheye/crustty"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/aicheye/crustty/v${pkgver}/LICENSE.md")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/crustty-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('3da00a7948bcbacf16707643e8c7cc722107127f9667912495fb0205929a6ccd')
sha256sums_x86_64=('a0328a00ff7d34bb936afb0c838162d42367b95db3b4b1af80f335bfe81fa674')

package() {
  install -Dm755 "crustty-v${pkgver}-${CARCH}-unknown-linux-gnu/crustty" "${pkgdir}/usr/bin/crustty"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
