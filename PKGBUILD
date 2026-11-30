# Maintainer: mestik78 mestik78@gmail.com

pkgname=omacal-bin
pkgver=6.11.0
pkgrel=1
pkgdesc="Native desktop calendar for Google Calendar, iCloud and any CalDAV server"
arch=('x86_64')
url="https://omacal.app/"
license=('unknown')
depends=('hicolor-icon-theme' 'webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator')
provides=('omacal')
conflicts=('omacal')
source=("${pkgname}-${pkgver}.deb::https://github.com/x3me/omacal/releases/download/v${pkgver}/omacal_${pkgver}_amd64.deb")
sha256sums=('bb0802a4d3c3cf976ae99c4d5981bbf31fd0f893b16812f29c2debaebeceb043')

package() {
    tar -xzf "${srcdir}/data.tar.gz" -C "${pkgdir}"
}
