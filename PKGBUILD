# Maintainer: Eric Busch <me@etbus.ch>
_name=pypkjs
pkgname=pypkjs
pkgver=3.1.0
pkgrel=1
pkgdesc="PebbleKit JS phone-app simulator, used by pebble-tool's managed QEMU emulator for JS/sensor emulation"
arch=('any')
url="https://github.com/coredevices/pypkjs"
license=('MIT')
depends=('python' 'python-gevent' 'python-gevent-websocket' 'python-greenlet'
         'python-peewee' 'python-pygeoip' 'python-pypng' 'python-dateutil'
         'python-requests' 'python-sh' 'python-six' 'python-websocket-client'
         'python-libpebble2' 'python-netaddr' 'python-quickjs-ng')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
source=("https://files.pythonhosted.org/packages/a8/06/19fd46aa0ad7f9926fc1c1b5eecd0f6e2ff0f1d6b92058f11b5152a7a2b1/$_name-$pkgver.tar.gz")
sha256sums=('80001d8307301cae93c93c6283e522fe90247ebf48019f317b4a4129669ef1c7')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
