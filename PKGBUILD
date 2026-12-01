# Maintainer: Eric Busch <me@etbus.ch>
_name=libpebble2
pkgname=python-libpebble2
pkgver=0.0.36
pkgrel=1
pkgdesc="Library for communicating with Pebble smartwatches over the Pebble protocol"
arch=('any')
url="https://github.com/pebble-dev/libpebble2"
license=('MIT')
depends=('python' 'python-websocket-client' 'python-pyserial' 'python-six')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
source=("https://files.pythonhosted.org/packages/fd/31/890ea7ce1ee905b2ee0934c520573ed94531462ec835ff3a9dae1ca202e8/$_name-$pkgver.tar.gz")
sha256sums=('7aa5c7c52fe1ab06a60d1db048a8941291da4ea47c2d43d900d7fccbe84f4c15')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
