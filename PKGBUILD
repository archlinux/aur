# Maintainer: Mark Collins <tera_1225 [aaht] hotmail ðot com>
pkgname=puck
pkgver=2.3.71
pkgrel=1
pkgdesc="Program for the use and computation of kinship data"
arch=(any)
url="https://www.kintip.net/"
license=('GPL-1.0-or-later')
depends=('jre8-openjdk')
source=("${pkgname}-${pkgver}.zip::https://www.devinsy.fr/Puck/${pkgname}-${pkgver}.zip"
 	    "puck.desktop")
noextract=()
sha256sums=('75cd2c3a0a942054e21817e81e3f5b19ddf5b816f5a2c4274d1be12a646f2d77'
            '068e53ce69005737d84ac37dfd7a65807a149293e10655952c92b214b6c4e34e')

package() {
	install -d -m755 "${pkgdir}/opt/puck"
	install -D -m644  ${pkgname}-${pkgver}/puck.jar "${pkgdir}/opt/puck"
	install -d -m755 "${pkgdir}/usr/share/applications/"
	install -D -m644 "puck.desktop" "${pkgdir}/usr/share/applications/"
}
