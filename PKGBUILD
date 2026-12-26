# Maintainer: a821 at (nospam) mail dot de
# Contributor: acxz <akashpatel2008 at yahoo dot com>

pkgname=python-chess
pkgver=2.1.0
pkgrel=1
pkgdesc="Chess library with move generation/validation and common format support"
arch=(any)
url=https://github.com/niklasf/python-chess
license=('GPL-3.0-or-later')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/niklasf/$pkgname/archive/v$pkgver.tar.gz")
sha256sums=('fe5193a3235713e8efa5eb48024203201e2d2359c281e99cb25b99d97576f6e6')

build() {
  cd $pkgname-$pkgver
  python -m build --wheel --no-isolation
}

check() {
  cd $pkgname-$pkgver
  python -m unittest -v
}

package() {
  cd $pkgname-$pkgver
  python -m installer --destdir="$pkgdir" dist/*.whl
}
