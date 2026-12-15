# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-qt
pkgver=1.1.0
pkgrel=1
pkgdesc="Graphical User Interface (GUI) for NBFC-Linux (Qt-based)"
arch=('any')
url="https://github.com/nbfc-linux/nbfc-qt"
makedepends=('python3')
depends=('nbfc-linux>=0.4.0' 'python-pyqt6' 'polkit')
license=('GPL-3.0-only')
source=("https://github.com/nbfc-linux/${pkgname}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('eda189d531bc6eda3d80412344e29882044262dc6678ffc8bc5a248df916d7c1')

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"

  make QT_VERSION=6
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"

  make DESTDIR="${pkgdir}" install
}

# vim:set ts=2 sw=2 et:
