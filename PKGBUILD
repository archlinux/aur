# Maintainer: J. Nathanael Philipp (jnphilipp) <nathanael@philipp.land>

_pkg="isbnlib"
_name="python-${_pkg}"
pkgname="${_name}2"
pkgver=3.11.27
pkgrel=1
pkgdesc="Extract, clean, transform, hyphenate and metadata for ISBNs"
arch=(any)
url="https://github.com/hans-fritz-pommes/isbnlib"
license=(LGPL-3.0-or-later)
provides=("${_name}")
conflicts=("${_name}")
depends=(python)
makedepends=(python-{build,installer,setuptools})
checkdepends=(python-pytest)
source=("${_pkg}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=("20164e496cc4345908b32404fba2ad83ba5510330c98c1e5983b289eab2e9e66")

build() {
	cd "${_pkg}-$pkgver"
	python -m build -wn
}

check() {
	cd "${_pkg}-$pkgver"
	python -m pytest -m 'not network' --override-ini="addopts="
}

package() {
	cd "${_pkg}-$pkgver"
	python -m installer -d "$pkgdir" dist/*.whl
}
