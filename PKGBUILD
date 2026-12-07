# Maintainer: sanjayadanushka <sanjayadanushka073@gmail.com>
pkgname=scaffy
pkgver=0.4.0
pkgrel=1
pkgdesc="Generate a complete FastAPI backend project"
arch=('any')
url="https://github.com/sanjayadanushka712/Scaffy"
license=('MIT')
depends=('python' 'python-jinja')
makedepends=('python-build' 'python-installer' 'python-hatchling' 'python-wheel')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3b1005946442d21b20a64f8ba86692893ddd5ffb91d3ad2a56ff7a998d42341f')

build() {
  cd "Scaffy-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "Scaffy-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
