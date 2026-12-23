# Maintainer: Eric Busch <me@etbus.ch>
_name=pebble_tool
pkgname=pebble-tool
pkgver=5.5.1
pkgrel=1
pkgdesc="Command-line tool for the Pebble SDK: build, install and debug apps for Pebble smartwatches"
arch=('any')
url="https://github.com/coredevices/pebble-tool"
license=('MIT')
depends=('python' 'python-cobs' 'python-colorama' 'python-freetype-py'
         'python-google-auth' 'python-google-auth-oauthlib' 'python-httplib2'
         'python-libpebble2' 'python-oauth2client' 'python-pillow'
         'python-packaging' 'python-progressbar' 'python-pyasn1'
         'python-pyasn1-modules' 'python-pyqrcode' 'python-pyserial'
         'python-pypng' 'python-requests' 'python-rsa' 'python-six'
         'python-sourcemap' 'python-websocket-client' 'websockify'
         'python-wheel' 'npm' 'pypkjs')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling')
source=("https://files.pythonhosted.org/packages/79/6f/567696b1e07df27b304d931f30975d3b1be6b27fddf9d0f045b3483e651a/$_name-$pkgver.tar.gz")
sha256sums=('d2d7d26b723b6d39086d840ce6b9bb70b202b4e1af0b1fa066d916da880c3539')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
