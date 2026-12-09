# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Michael Riegert <michael at eowyn net>

pkgname=python-pycdlib
_pkgname="${pkgname#python-}"
pkgver=1.23.0
pkgrel=1
pkgdesc='Python library to read and write ISOs'
arch=(any)
url='https://github.com/clalancette/pycdlib'
license=(LGPL-2.1-or-later)
depends=(python)
makedepends=(python-build python-installer python-setuptools python-wheel)
# checkdepends=(python-pytest cdrkit)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha512sums=('0fe7e59519d6de466c639480f7e221853d91c2630285b34fefb25a576b12fdddace7d05ca9514f5d310ddf4c39924c981c0f9dcbc069f657a9078bc06ccb3871')

build() {
    cd "$_pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

# check() {
#     cd "$_pkgname-$pkgver"
#     pytest
# }

package() {
    cd "$_pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
