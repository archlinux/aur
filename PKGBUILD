# Maintainer: a821 at (nospam) mail dot de
# Contributor: acxz <akashpatel2008 at yahoo dot com>

pkgname=python-chess
pkgver=2.0.0
pkgrel=1
pkgdesc="Chess library with move generation/validation and common format support"
arch=(any)
url=https://github.com/niklasf/python-chess
license=('GPL-3.0-or-later')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/niklasf/$pkgname/archive/v$pkgver.tar.gz")
sha256sums=('8f85193b1142edeac0a4e2de36c90c708b3a6dab11ef24efd24e9237ef6acddc')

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
