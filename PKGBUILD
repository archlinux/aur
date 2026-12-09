# Maintainer: Pig Monkey <pm@pig-monkey.com>

pkgname=goesimage
pkgver=0.1.5
pkgrel=1
pkgdesc="Download the latest image from a NOAA Geostationary Operational Environment Satellite, optionally setting it as the desktop background."
arch=("any")
depends=("bash" "curl" "imagemagick>=7")
optdepends=("feh: set the image as the X wallpaper (without -o)")
license=('custom: Public Domain')
url="https://github.com/pigmonkey/goesimage"
source=(${pkgname}-${pkgver}.tar.gz::https://github.com/pigmonkey/${pkgname}/archive/${pkgver}.tar.gz)
sha256sums=('f8b3bbbd83a7fbfc88ee9ffef129e280c304eda3c782764fcf4ef0723c5be903')

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 goesimage "${pkgdir}/usr/bin/goesimage"
  install -Dm644 UNLICENSE "${pkgdir}/usr/share/licenses/${pkgname}/UNLICENSE"
}
