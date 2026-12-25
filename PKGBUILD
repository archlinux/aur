# Maintainer: Iyán Méndez Veiga <me (at) iyanmv (dot) com>
_name=qiskit-addon-slc
pkgname=python-$_name
pkgver=0.2.1
pkgrel=2
pkgdesc="Reducing PEC sampling overhead with shaded lightcones (DEPRECATED)"
arch=(any)
url=https://github.com/Qiskit/qiskit-addon-slc
license=(Apache-2.0)
depends=(
    python-matplotlib
    python-pauli-prop
    python-plotly
    python-qiskit
    python-rustworkx
    python-samplomatic
)
makedepends=(
    git
    python-build
    python-installer
    python-maturin
)
checkdepends=(
    python-pytest
    python-pytest-subtests
    python-qiskit-ibm-runtime
)
source=($_name::git+https://github.com/Qiskit/$_name.git#tag=$pkgver)

b2sums=('6510a6b4d4c4a465690935c968c8c47736dd14187d30c5029056ce1d4f10a82349c3d05c4cab461cc7c7b1f26dae812e212da698b65f11308974e51539e7c1a3')

build() {
    cd $_name
    python -m build --wheel --no-isolation
}

check() {
    cd $_name
    python -m venv --system-site-packages test-env
    test-env/bin/python -m installer dist/*.whl
    rm -rf ${_name//-/_}
    test-env/bin/python -P -m pytest -o addopts="" tests
}

package() {
    cd $_name
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -D -m644 LICENSE.txt "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}
