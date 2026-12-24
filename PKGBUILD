# Maintainer: Antonio Rojas <arojas@archlinux.org>
# Maintainer: Felix Yan <felixonmars@archlinux.org>

pkgname=python-pyqt5-chart
pkgver=5.15.8
pkgrel=2
pkgdesc='Python bindings for QtCharts'
arch=(x86_64)
url='https://www.riverbankcomputing.com/software/pyqtchart/intro'
license=('GPL-3.0-only')
depends=(qt5-charts python-pyqt5)
makedepends=(sip pyqt-builder)
conflicts=(python-pyqtchart)
provides=(python-pyqtchart)
replaces=(python-pyqtchart)
source=(https://pypi.python.org/packages/source/P/PyQtChart/pyqtchart-$pkgver.tar.gz)
sha256sums=('921f0facf94e85af1193757b968a537e69c3ce91197355674817eb27ec7a066d')

build() {
  cd pyqtchart-$pkgver
  sip-build \
    --no-make \
    --api-dir /usr/share/qt/qsci/api/python
  cd build
  make
}

package_python-pyqt5-chart(){
  cd pyqtchart-$pkgver/build
  make INSTALL_ROOT="$pkgdir" install
}
