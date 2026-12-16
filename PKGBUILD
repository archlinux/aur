# Maintainer: Smoolak <smoolak@gmail.com>
# Contributor: redponike <proton (dot) me>
# Contributor: a821
# Contributor: Alexandr Parkhomenko <it@52tour.ru>

pkgname=python-orange-canvas-core
pkgver=0.2.11
pkgrel=1
pkgdesc="Orange Canvas core workflow editor."
arch=('x86_64')
url="https://orangedatamining.com"
license=('GPL-3.0-only')
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
  'python-trubar>=0.3.3'
)
depends=(
  'python'
  'python-anyqt>=0.2.0'
  'qt5-svg'
  'python-docutils'
  'python-commonmark>=0.8.1'
  'python-requests'
  'python-requests-cache'
  'python-pip>=18'
  'python-dictdiffer'
  'python-qasync>=0.10.0'
  'python-packaging'
  'python-numpy'
  'python-truststore'
)
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/biolab/orange-canvas-core/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('b61d0e5572a365dacbf02e4f89031424417de319524d05bbd968695fab66f31b')

build() {
  cd "${srcdir}/orange-canvas-core-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "${srcdir}/orange-canvas-core-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
