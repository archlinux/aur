# Maintainer: Deon Spengler <deon@spengler.co.za>

# Held at the 9.1 series on purpose: ledfx 2.2.x requires aiosendspin>=9.1.1,<9.2.0
# and does not work with the 10.x and later client API.
# Obsolete once LedFx 3.0.0 (aiosendspin 14) is released.

pkgname=python-aiosendspin9.1
_name=aiosendspin
pkgver=9.1.1
pkgrel=1
pkgdesc="Async Python implementation of the Sendspin Protocol (9.1 series, as required by LedFx 2.2)"
arch=('any')
url="https://pypi.org/project/aiosendspin/"
license=('Apache-2.0')
depends=(
    'python'
    'python-aiohttp'
    'python-cpace'
    'python-cryptography'
    'python-mashumaro'
    'python-noiseprotocol'
    'python-orjson'
    'python-zeroconf'
)
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=(
    'python-av: server, source and asrc features'
    'python-numpy: server, source and asrc features'
    'python-pillow: server feature'
    'python-soxr: asrc feature'
)
provides=("python-aiosendspin=$pkgver")
conflicts=('python-aiosendspin')
source=("https://files.pythonhosted.org/packages/source/a/aiosendspin/$_name-$pkgver.tar.gz")
sha256sums=('1e9a33ec5b6dcbc16b4f03c07586195beaa80eb2e5ba4254b97979ae0e0ec4b7')

build() {
    cd "$_name-$pkgver"

    python -m build --wheel --no-isolation
}

package() {
    cd "$_name-$pkgver"

    python -m installer --destdir="$pkgdir" dist/*.whl
}
