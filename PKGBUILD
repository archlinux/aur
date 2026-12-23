# Maintainer: Eric Busch <me@etbus.ch>
_name=libpebble2
pkgname=python-libpebble2
pkgver=0.0.38
pkgrel=1
pkgdesc="Library for communicating with Pebble smartwatches over the Pebble protocol"
arch=('any')
url="https://github.com/pebble-dev/libpebble2"
license=('MIT')
depends=('python' 'python-websocket-client' 'python-pyserial' 'python-six')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
source=("https://files.pythonhosted.org/packages/fa/c3/e4696a91e18bba2549418e8da6aec1a7c554e96cc112c2b5041795612cc9/$_name-$pkgver.tar.gz")
sha256sums=('6a63596ab3c850478a75f6a7d7385f345e03d525e55d6f1bde3b63a58e2320b3')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
