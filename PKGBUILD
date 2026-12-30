# Maintainer: Akrata
pkgname=kolektive-icon-theme
pkgver=1.1.0
pkgrel=1
pkgdesc="Icon theme that combines MoreWaita with the Breeze cursor theme and a modified version of the Amy-Plasma-Themes folder theme"
arch=("any")
url="https://github.com/Akr4ta/kolektive-icon-theme"
license=("GPL3")
depends=('adwaita-icon-theme')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Akr4ta/${pkgname}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('79a201db28245002cea04895210e462d13a77d0dda9892b2ce673e12b9afbe15')

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  install -dm755 "${pkgdir}/usr/share/icons/"
  cp -r kolektive-nokto "${pkgdir}/usr/share/icons/"
  cp -r kolektive-blue "${pkgdir}/usr/share/icons/"
}
