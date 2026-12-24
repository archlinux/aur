# Maintainer: Antonio Rojas <arojas@archlinux.org>
# Maintainer: Felix Yan <felixonmars@archlinux.org>

pkgname=python-pyqt5-3d
pkgver=5.15.8
pkgrel=2
pkgdesc='Python bindings for Qt3D'
arch=(x86_64)
url='https://www.riverbankcomputing.com/software/pyqt3d/intro'
license=('GPL-3.0-only')
depends=(qt5-3d python-pyqt5)
makedepends=(sip pyqt-builder)
conflicts=(python-pyqt3d)
provides=(python-pyqt3d)
replaces=(python-pyqt3d)
source=(https://pypi.python.org/packages/source/P/PyQt3D/pyqt3d-$pkgver.tar.gz)
sha256sums=('e59f9f75900bc1ec9036475d304aca4c07d7506b5c1b1a2770040b889fb603cb')

build() {
  cd pyqt3d-$pkgver
  sip-build \
    --no-make \
    --api-dir /usr/share/qt/qsci/api/python
  cd build
  make
}

package_python-pyqt5-3d(){
  cd pyqt3d-$pkgver/build
  make INSTALL_ROOT="$pkgdir" install
}
