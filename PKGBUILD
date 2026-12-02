# Maintainer: Donald Webster <fryfrog@gmail.com>

pkgname=python-apify-fingerprint-datapoints
_name=apify_fingerprint_datapoints
pkgver=0.17.0
pkgrel=1
pkgdesc="Fingerprint datapoints files collected by Apify and originally stored at https://github.com/apify/fingerprint-suite."
arch=(any)
url="https://pypi.org/project/apify-fingerprint-datapoints/"
license=(Apache)
depends=(python)
makedepends=(python-build python-installer python-wheel python-hatchling)
source=("https://pypi.org/packages/source/${_name:0:1}/$_name/$_name-$pkgver.tar.gz")
sha256sums=('9404ac1956c133ef2a2bff3ad700d0fe606a3ada3c06b13cb98bb4dd1dbc691b')

build() {
    cd $_name-$pkgver
    python -m build --wheel --no-isolation
}

package() {
    cd $_name-$pkgver
    python -m installer --destdir="$pkgdir" dist/*.whl
}
