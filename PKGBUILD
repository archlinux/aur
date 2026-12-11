# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-qt
pkgver=0.6.0
pkgrel=1
pkgdesc="Graphical User Interface (GUI) for NBFC-Linux (Qt-based)"
arch=('any')
url="https://github.com/nbfc-linux/nbfc-qt"
makedepends=('python3')
depends=('nbfc-linux>=0.4.0' 'python-pyqt6' 'polkit')
license=('GPL-3.0-only')
source=("https://github.com/nbfc-linux/${pkgname}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('2125c77da2039476af5511bbe15f6c686a6a3a27acc2384263bf12ae24e5034b')

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"

  make QT_VERSION=6
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"

  make DESTDIR="${pkgdir}" install
}

# vim:set ts=2 sw=2 et:
