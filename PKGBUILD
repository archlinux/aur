# Maintainer: Andrej Radović <r.andrej@gmail.com>
pkgname=python-inventree
_name=${pkgname#python-}
pkgver=0.25.1
pkgrel=1
pkgdesc="Python interface for InvenTree inventory management system"
url="https://github.com/inventree/inventree-python/"
depends=(
    'python>=3.9'
    'python-requests>=2.27.0'
    'python-urllib3>=2.3.0'
)
makedepends=(python-build python-installer python-wheel 'python-setuptools>=75.3.2')
checkdepends=(python-pytest)
license=('MIT')
arch=('any')
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
sha256sums=('ecf23e7f0f440c8a3f13be3031e09f9990c5654550dc1bed5d322e647bc7783c')

build() {
	cd "$srcdir/$_name-$pkgver"
    python -m build --wheel --no-isolation
}

check() {
    cd "$srcdir/$_name-$pkgver"
    # Other upstream tests require a running InvenTree server with test fixtures.
    python -m pytest test/test_api.py::URLTests
}

package() {
	cd "$srcdir/$_name-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
