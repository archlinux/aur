# Maintainer: mestik78 mestik78@gmail.com

pkgname=omacal-bin
pkgver=6.17.0
pkgrel=1
pkgdesc="Native desktop calendar for Google Calendar, iCloud and any CalDAV server"
arch=('x86_64')
url="https://omacal.app/"
license=('unknown')
depends=('hicolor-icon-theme' 'webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator')
provides=('omacal')
conflicts=('omacal')
source=("${pkgname}-${pkgver}.deb::https://github.com/x3me/omacal/releases/download/v${pkgver}/omacal_${pkgver}_amd64.deb")
sha256sums=('2201667a24ad03643942f25ac533ced515fa736bf6a70af8b2323175f1795029')

package() {
    tar -xzf "${srcdir}/data.tar.gz" -C "${pkgdir}"
}
