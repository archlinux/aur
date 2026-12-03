# Maintainer: Luis Aranguren <pizzaman@hotmail.com>

pkgname=python-jsonrpcclient
_name=jsonrpcclient
pkgver=4.2.1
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
sha256sums=('3a9af03722a86706a7e6f9878b5a1627a18d9b06b5b3d523a921afcde29e0b73')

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
