# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=tuxlava
pkgver=0.30.0
pkgrel=1
pkgdesc="Python library and command line tool for generating LAVA jobs"
arch=('any')
url="https://tuxlava.org/"
license=('MIT')
depends=('python' 'python-jinja' 'python-requests' 'python-yaml')
makedepends=('python-build' 'python-installer' 'python-flit-core')
checkdepends=('python-pytest' 'python-pytest-mock')
source=("https://files.pythonhosted.org/packages/source/t/tuxlava/tuxlava-$pkgver.tar.gz")
sha256sums=('25f0f525cd6dde31915666448928d91a87e8beea13480f5ea753b33fe494489b')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  PYTHONPATH="$PWD" pytest
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
