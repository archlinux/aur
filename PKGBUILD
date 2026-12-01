# Maintainer: Eric Busch <me@etbus.ch>
_name=pebble_tool
pkgname=pebble-tool
pkgver=5.3.0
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
source=("https://files.pythonhosted.org/packages/e3/56/5232f5f1b83f77b9d8e5d2bec9362fe24788cc5cc2f1865f390b3fe4572a/$_name-$pkgver.tar.gz")
sha256sums=('168bf45c7ce4e2bbfaf16d2fc4e7ceee3fa3e5bd45c7b075da74be79cfd21c0b')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
