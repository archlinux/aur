# Maintainer: Iyán Méndez Veiga <me (at) iyanmv (dot) com>
pkgname=python-liboqs
_name=liboqs-python
pkgver=0.17.0
pkgrel=1
pkgdesc="Python 3 bindings for liboqs"
arch=(any)
url=https://github.com/open-quantum-safe/liboqs-python
license=(MIT)
depends=(
    liboqs
    python
)
makedepends=(
    git
    python-build
    python-hatchling
    python-installer
)
checkdepends=(
    python-nose2
    python-pyasn1
    python-pyasn1-alt-modules
)
source=($_name::git+https://github.com/open-quantum-safe/$_name.git#tag=$pkgver)
b2sums=('e8df6adbac7ee7dcf3fdfb25c9d1012a952e4c46b4e25f59d8117277178b2f3662fffcb546e287bc39c4ec680e17eaf06c9636eb4f1a84f44034645c4091b543')

build() {
    cd $_name
    python -m build --wheel --no-isolation
}

check() {
    cd $_name
    python -m venv --system-site-packages test-env
    test-env/bin/python -m installer dist/*.whl
    PYOQS_ENABLE_FAULTHANDLER=1 test-env/bin/python -P -m nose2 --verbose
}

package() {
    cd $_name
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE.txt "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}
