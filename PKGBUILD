# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ai-distiller-bin
pkgver=1.6.0
pkgrel=1
pkgdesc="Extract essential public APIs, types and structure from large codebases for AI"
arch=('x86_64' 'aarch64')
url="https://github.com/janreges/ai-distiller"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/janreges/ai-distiller/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/aid-linux-amd64-v${pkgver}.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/aid-linux-arm64-v${pkgver}.tar.gz")
sha256sums=('9ed20aece3cd03984e231cd26b4d0dc0847f34507f148e668eac0fd29a2ab9c9')
sha256sums_x86_64=('c7514ead218c0c8f89ea77daedfcf2a07adf7cae957d7d703a7050fde2ef341b')
sha256sums_aarch64=('1a127e903762c19e664848b9e60f969808129fb631ede9e7aafa7f3e20284605')

package() {
  install -Dm755 "aid" "${pkgdir}/usr/bin/aid"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
