# Maintainer: Luis Aranguren <pizzaman@hotmail.com>

pkgname=python-jsonrpcclient
_name=jsonrpcclient
pkgver=5.0.0rc1
pkgrel=1
pkgdesc="Send JSON-RPC requests in Python."
arch=('any')
depends=('python')
makedepends=('python-setuptools' 'python-flit-core' 'python-build' 'python-installer')
checkdepends=('python-pytest-asyncio' 'python-pytest')
url="https://github.com/explodinglabs/jsonrpcclient"
license=('MIT')
options=('!emptydirs')
source=($pkgname-$pkgver.tar.gz::https://github.com/bensynapse/$_name/releases/download/v$pkgver/$_name-$pkgver.tar.gz)
sha256sums=('68079108781e4e665d3f027189c0621b86afc15eeb63c38cd251c5b2ebea8d1e')

build() {
  cd "$srcdir/$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check(){
  cd "$srcdir/$_name-$pkgver"
  pytest tests --ignore=tests/test_version.py
}

package() {
  cd "$srcdir/$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/license"
}
