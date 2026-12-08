# Maintainer: Iyán Méndez Veiga <me (at) iyanmv (dot) com>
_name=qiskit-addon-cutting
pkgname=python-${_name}
pkgver=0.10.1
pkgrel=1
pkgdesc="Reduce width and depth of quantum circuits by cutting gates and wires"
arch=(any)
url=https://github.com/Qiskit/qiskit-addon-cutting
license=(Apache-2.0)
depends=(
    python-numpy
    python-qiskit
    python-rustworkx
)
makedepends=(
    git
    python-build
    python-installer
    python-hatchling
)
checkdepends=(
    python-ddt
    python-pytest
    python-qiskit-aer
    python-qiskit-ibm-runtime
)
source=($_name::git+https://github.com/Qiskit/$_name.git#tag=$pkgver)
b2sums=('4ed7e8dbd9ef8de06ca39aacece4d81a965849b105dd904c31d5c1687257c5a9f0d683ec08afc5b88fdc58ec859f86fd958009ddf5e2cf8c7d21c932c3812d85')

build() {
    cd $_name
    python -m build --wheel --no-isolation
}

check() {
    cd $_name
    python -m venv --system-site-packages test-env
    test-env/bin/python -m installer dist/*.whl
    rm -rf ${_name//-/_}
    test-env/bin/python -P -m pytest -o addopts="" test
}

package() {
    cd $_name
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -D -m644 LICENSE.txt "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}
