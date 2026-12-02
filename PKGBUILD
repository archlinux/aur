# Maintainer: jskier <jay@jskier.com>
# Contributor: mutantmonkey <aur@mutantmonkey.in>
pkgname=python-twilio
pkgver=9.13.1
pkgrel=1
pkgdesc="A module for using the Twilio REST API and generating valid TwiML."
arch=('any')
url="https://github.com/twilio/twilio-python"
license=('MIT')
depends=('python' 'python-requests' 'python-pyjwt' 'python-aiohttp' 'python-aiohttp-retry')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
options=(!emptydirs)
source=("$pkgname-$pkgver.tar.gz::https://github.com/twilio/twilio-python/archive/${pkgver}.tar.gz"
        'LICENSE')
sha256sums=('ccf1023b1011d04f9fa1d8ee99af10318ff86fc9de6127d01d950026dabbbbf9'
            '17db7e6dddc3a621518f20dd4b35dac73f25160680d2a4858654eca1019bdea6')

build() {
  cd "$srcdir/twilio-python-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$srcdir/twilio-python-$pkgver"
  python -c "import sys; sys.path.insert(0, '.'); import twilio; from twilio.rest import Client; print('twilio', twilio.__version__)"
}

package() {
  cd "$srcdir/twilio-python-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 ../LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
