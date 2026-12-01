# Maintainer: redponike <proton (dot) me>
# Contributor: a821
# Contributor: Alexandr Parkhomenko <it@52tour.ru>

pkgname=python-orange-widget-base
_pkgname=orange-widget-base
pkgver=4.29.0
pkgrel=1
pkgdesc="Base widget and workflow definitions for Orange."
arch=('any')
url="http://orange.biolab.si/"
license=('GPL-3.0-or-later')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel' 'python-trubar>=0.3.3')
depends=('python'
         'python-matplotlib'
         'python-pyqtgraph'
         # The public pyqtgraph package imports colorama from its debug module.
         'python-colorama'
         'python-anyqt'
         'python-typing_extensions'
         'python-orange-canvas-core>=0.2'
         'python-orange-canvas-core<0.3')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/biolab/orange-widget-base/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('f328065ae7468f0ffebba877516b9c956364840fbb67c89ee57a980a26f86f5e')

build() {
  cd "${srcdir}/$_pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "${srcdir}/$_pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
