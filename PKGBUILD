# Maintainer: Antonio Rojas <arojas@archlinux.org>
# Maintainer: Felix Yan <felixonmars@archlinux.org>

pkgname=python-pyqt5-datavisualization
pkgver=5.15.7
pkgrel=1
pkgdesc='Python bindings for QtDataVisualization'
arch=(x86_64)
url='https://www.riverbankcomputing.com/software/pyqtdatavisualization/intro'
license=('GPL-3.0-only')
depends=(qt5-datavis3d python-pyqt5)
makedepends=(sip pyqt-builder)
conflicts=(python-pyqtdatavisualization)
provides=(python-pyqtdatavisualization)
replaces=(python-pyqtdatavisualization)
source=(https://pypi.python.org/packages/source/P/PyQtDataVisualization/pyqtdatavisualization-$pkgver.tar.gz
        fix-minimum-abi-version.patch)
sha256sums=('3873d4c389f846c96f80144edf4e5f645973e8c349b3d00f053f0c4161143a3e'
            'e7bec3fd96b813ee7e6000800917df2a51b329eca006db3877f29d0d8c966038')

prepare() {
  cd pyqtdatavisualization-$pkgver
  patch -Np1 -i "$srcdir/fix-minimum-abi-version.patch"
}

build() {
  cd pyqtdatavisualization-$pkgver
  sip-build \
    --no-make \
    --api-dir /usr/share/qt/qsci/api/python
  cd build
  make
}

package_python-pyqt5-datavisualization(){
  cd pyqtdatavisualization-$pkgver/build
  make INSTALL_ROOT="$pkgdir" install
}
