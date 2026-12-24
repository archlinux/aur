# Maintainer: Antonio Rojas <arojas@archlinux.org>
# Maintainer: Felix Yan <felixonmars@archlinux.org>

pkgname=python-pyqt5-networkauth
pkgver=5.15.7
pkgrel=2
pkgdesc="Python bindings for QtNetworkAuth"
arch=(x86_64)
url="https://www.riverbankcomputing.com/software/pyqtnetworkauth/intro"
license=('GPL-3.0-only')
depends=(qt5-networkauth python-pyqt5)
makedepends=(sip pyqt-builder)
source=("https://pypi.python.org/packages/source/P/PyQtNetworkAuth/pyqtnetworkauth-$pkgver.tar.gz")
sha256sums=('9520d5341be02f8d09da99260ea5f88222564c7f3d50409b92ca613a317a2a7e')

build() {
  cd pyqtnetworkauth-$pkgver
  sip-build \
    --no-make \
    --api-dir /usr/share/qt/qsci/api/python
  cd build
  make
}

package_python-pyqt5-networkauth(){
  cd pyqtnetworkauth-$pkgver/build
  make INSTALL_ROOT="$pkgdir" install
}
