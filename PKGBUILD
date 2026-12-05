# Maintainer: Humberto Alves

pkgname=pacdelta
pkgver=0.5.0
pkgrel=1
pkgdesc="Fast, byte-exact pacman sync database updates over slow links"
arch=('any')
url="https://github.com/hjalves/pacdelta"
license=('MIT')
depends=('python>=3.14' 'curl' 'gzip')
optdepends=('pacman-contrib: pacdelta-checkupdates')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('78adfab0172ddd195ada5083443ff0e8487624a9d9a3a62de0b686d75af952d5')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  PYTHONPATH=src python -m unittest discover -s tests
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm755 scripts/pacdelta-checkupdates "$pkgdir/usr/bin/pacdelta-checkupdates"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
