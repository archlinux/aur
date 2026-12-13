# Maintainer: Iyán Méndez Veiga <me (at) iyanmv (dot) com>
_name=qiskit-addon-aqc-tensor
pkgname=python-${_name}
pkgver=0.4.0
pkgrel=1
pkgdesc="Approximate quantum compilation with tensor networks"
arch=(any)
url=https://github.com/Qiskit/qiskit-addon-aqc-tensor
license=(Apache-2.0)
depends=(
    python-numpy
    python-plum-dispatch
    python-qiskit
    python-scipy
    python-wrapt
)
makedepends=(
    git
    python-build
    python-installer
    python-hatchling
)
checkdepends=(
    python-pytest
    python-pytest-randomly
    python-pytest-subtests
    python-qiskit-addon-utils
)
source=($_name::git+https://github.com/Qiskit/$_name.git#tag=$pkgver)
b2sums=('7f1354fcf9f317b35e17d005c8c417050a26864a194bc20f2764d3cb81cf3b13feb8db0717b03ab2cc2cb9a911b84507369f980580588ff39b553f97117fde32')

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
