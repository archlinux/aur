# Maintainer: El Bachir <bachiralfa@gmail.com>

pkgname=python-odrpack
pkgver=0.8.0
pkgrel=1
pkgdesc="Python bindings for the odrpack95 solver"
arch=('x86_64')
url="https://github.com/HugoMVale/odrpack-python"
license=('MIT')
depends=(python python-numpy)
makedepends=(python-build python-installer python-pip meson meson-python ninja gcc-fortran)
checkdepends=(python-pytest)
source=("$pkgname-$pkgver.tar.gz::https://github.com/HugoMVale/odrpack-python/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('75a4efbdac7fa9b3f49d68937b32fa012c50f5bd56c2da1b82d00bb3b445aafe')

build() {
	cd "$srcdir/odrpack-python-$pkgver"
	python -m build --wheel --no-isolation
}

check() {
	cd "$srcdir/odrpack-python-$pkgver"
	python -m venv --system-site-packages test-env
	test-env/bin/python -m pip install --no-deps dist/*.whl
	test-env/bin/python -m pytest
}

package() {
	cd "$srcdir/odrpack-python-$pkgver"
	python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
