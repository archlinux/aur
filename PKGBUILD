# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=tuxlava
pkgver=0.32.0
pkgrel=1
pkgdesc="Python library and command line tool for generating LAVA jobs"
arch=('any')
url="https://tuxlava.org/"
license=('MIT')
depends=('python' 'python-jinja' 'python-requests' 'python-yaml')
makedepends=('python-build' 'python-installer' 'python-flit-core')
checkdepends=('python-pytest' 'python-pytest-mock')
source=("https://files.pythonhosted.org/packages/source/t/tuxlava/tuxlava-$pkgver.tar.gz")
sha256sums=('dd0512dbdd58846094406c570703618f29b58c79044553040cdc193eb977922f')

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
