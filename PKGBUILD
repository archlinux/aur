# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=crustty-bin
pkgver=1.0.0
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
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/crustty-linux-x64.zip")
sha256sums=('3da00a7948bcbacf16707643e8c7cc722107127f9667912495fb0205929a6ccd')
sha256sums_x86_64=('a5006fffb8313038bc14fe8e99df228d204d18d9345bb3f9faac99ccd927ed99')

package() {
  install -Dm755 "crustty" "${pkgdir}/usr/bin/crustty"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
