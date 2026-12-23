# Maintainer: Jeremy MountainJohnson <jay@jskier.com>
pkgname=python-mdzip-core
_name=mdzip-core-python
pkgver=0.1.0
pkgrel=1
pkgdesc='Read, write and validate MDZip (.mdz) archives in Python'
arch=('any')
url='https://github.com/mdzip-project/mdzip-core-python'
license=('Apache-2.0')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a35ffe560b0aeb00d53102f857925453dd1f7d85915ce61c3cdbd98a58dbaced')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_name-$pkgver"
  PYTHONPATH=src python -m unittest discover -s tests -t .
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
