# Maintainer: Antonio Rojas <arojas@archlinux.org>
# Maintainer: Felix Yan <felixonmars@archlinux.org>

pkgname=python-pyqt5-purchasing
pkgver=5.15.7
pkgrel=2
pkgdesc='Python bindings for QtPurchasing'
arch=(x86_64)
url='https://www.riverbankcomputing.com/software/pyqtpurchasing/intro'
license=('GPL-3.0-only')
depends=(qt5-purchasing python-pyqt5)
makedepends=(sip pyqt-builder)
conflicts=(python-pyqtpurchasing)
provides=(python-pyqtpurchasing)
replaces=(python-pyqtpurchasing)
source=(https://pypi.python.org/packages/source/P/PyQtPurchasing/pyqtpurchasing-$pkgver.tar.gz)
sha256sums=('de102ad7ebdef4335ee4550e524de2bef776ccef6345fd24f219407766f9b2cc')

build() {
  cd pyqtpurchasing-$pkgver
  sip-build \
    --no-make \
    --api-dir /usr/share/qt/qsci/api/python
  cd build
  make
}

package_python-pyqt5-purchasing() {
  cd pyqtpurchasing-$pkgver/build
  make INSTALL_ROOT="$pkgdir" install
}
