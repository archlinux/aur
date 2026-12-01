# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=giga-grabber-bin
pkgver=1.4.2
pkgrel=1
pkgdesc="Fast Mega downloader"
arch=('x86_64')
url="https://github.com/chanderlud/giga-grabber"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/chanderlud/giga-grabber/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/giga-grabber-${pkgver}-ubuntu-22.04-standalone-x86_64")
sha256sums=('11da3e56f183654bf4add0932b07b33afa854b5d1d479bb794ff4dc878fa11ad')
sha256sums_x86_64=('75fd47f4a611e9008d13d5e8e60fd94b497241c827c4c93460eb341f226421ad')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/giga-grabber"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
