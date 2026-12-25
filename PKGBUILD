# Maintainer: Iyán Méndez Veiga <me (at) iyanmv (dot) com>
_name=qiskit-addon-opt-mapper
pkgname=python-$_name
pkgver=0.2.0
pkgrel=1
pkgdesc="Mapping combinatorial optimization problems to quantum computers"
arch=(any)
url=https://github.com/Qiskit/qiskit-addon-opt-mapper
license=(Apache-2.0)
depends=(
    python-cvxpy
    python-docplex
    python-networkx
    python-numpy
    python-qiskit
    python-rustworkx
    python-scipy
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
    python-pytest-subtests
)
source=($_name::git+https://github.com/Qiskit/$_name.git#tag=$pkgver)
b2sums=('85d8214d18d8163bad7965abedd859bc90aefd8b577650c2567a62836fe218ea9a7cdf6117af999d5aea3ce1fab5ee067d532ca4e65f4079c37e5af9d77bfa1a')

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
