# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-qt
pkgver=1.2.0
pkgrel=1
pkgdesc="Graphical User Interface (GUI) for NBFC-Linux (Qt-based)"
arch=('any')
url="https://github.com/nbfc-linux/nbfc-qt"
makedepends=('python3')
# fix: namcap E: Dependency hicolor-icon-theme detected and not included
# fix: namcap E: Dependency python detected and not included
depends=('nbfc-linux>=0.4.0' 'python' 'python-pyqt6' 'polkit' 'hicolor-icon-theme')
license=('GPL-3.0-or-later')
source=("$pkgname-$pkgver.tar.gz::https://github.com/nbfc-linux/${pkgname}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('6491799ecc766cebc341cf81c33bcb5c1044ac93a70c5e150b3f8334b4d02e92')

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"

  make QT_VERSION=6
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"

  make DESTDIR="${pkgdir}" install
}

# vim:set ts=2 sw=2 et:
