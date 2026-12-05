# Maintainer: Humberto Alves

pkgname=pacdelta
pkgver=0.5.1
pkgrel=1
pkgdesc="Fast, byte-exact pacman sync database updates over slow links"
arch=('any')
url="https://github.com/hjalves/pacdelta"
license=('MIT')
depends=('python>=3.14' 'curl' 'gzip')
optdepends=('pacman-contrib: pacdelta-checkupdates')
makedepends=('python-build' 'python-installer' 'python-setuptools')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8a8493728f9c05ff17c34e389416c53ab4d5025da94b9928c7973c4d44bf9bd7')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  PYTHONPATH=src python -m unittest discover -b -s tests
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm755 scripts/pacdelta-checkupdates "$pkgdir/usr/bin/pacdelta-checkupdates"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
