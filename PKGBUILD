# Maintainer: Deon Spengler <deon@spengler.co.za>
# Contributor: éclairevoyant
# Contributor: Gabriele Musco <emaildigabry at gmail dot com>

pkgname=python-openrgb
pkgver=0.3.8
pkgrel=1
pkgdesc="Python client for the OpenRGB SDK"
arch=(any)
license=(GPL-3.0-only)
depends=(openrgb python)
makedepends=(git python-setuptools)
source=("https://github.com/jath03/openrgb-python/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('08006a1ceb7a6e5e6bb1b8c039b9e7b2527f8003aae08aa06c45f40b79da2fe3')

build() {
    cd "openrgb-python-${pkgver}"
	python setup.py build
}

package() {
    cd "openrgb-python-${pkgver}"
	python setup.py install --root="$pkgdir" --optimize=1 --skip-build
}
