# Maintainer: Adrian Petrescu <adrian@apetre.sc>
pkgname=termpub
pkgver=2020.12.06.1
pkgrel=2
pkgdesc="Epubreader for the terminal"
arch=('any')
url="https://github.com/mdom/termpub"
license=('AGPL-3.0-only')
depends=('python')
optdepends=('python-pyphen: hyphenation')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$pkgname-$pkgver.tar.gz::https://github.com/mdom/$pkgname/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('f67678dc40dca88ad2ab92df46401f8f960bfc883bf5936c905419c5bf0cdd87')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  python tests.py
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
