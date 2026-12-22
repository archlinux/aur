# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tuiui-bin
pkgver=0.3.1
pkgrel=1
pkgdesc="Terminal window manager and desktop with floating windows, dock and launcher"
arch=('x86_64' 'aarch64')
url="https://github.com/jaylfc/tuiui"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/jaylfc/tuiui/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tuiui-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tuiui-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('cc280429fa624fcef1426c9f778c9ab2a87e5c7494a55371d687de3c66262e9f')
sha256sums_x86_64=('1ba504f12c604f05ff53b3e28ee88a61436302caaf86323612d2fb3ac86fde1d')
sha256sums_aarch64=('2b53b0951476f1a0444bdc44be28d1d526afeb64b0d204ecc75bc71e4dbeed15')

package() {
  install -Dm755 "tuiui" "${pkgdir}/usr/bin/tuiui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
