# Maintainer: Iyán Méndez Veiga <me (at) iyanmv (dot) com>
_name=qiskit-addon-sqd
pkgname=python-$_name
pkgver=0.14.2
pkgrel=1
pkgdesc="Sample-based Quantum Diagonalization"
arch=(any)
url=https://github.com/Qiskit/qiskit-addon-sqd
license=(Apache-2.0)
depends=(
    python-jax
    python-jaxlib
    python-numpy
    python-pyscf
    python-qiskit
    python-scipy
)
makedepends=(
    git
    python-build
    python-installer
    python-hatchling
)
# optdepends=(
#     'python-fulqrum'
#     'python-primme'
#     'python-sbd-eigensolver'
# )
checkdepends=(python-pytest)
source=($_name::git+https://github.com/Qiskit/$_name.git#tag=$pkgver)
b2sums=('de1186fbd88ff4d2347a90ab2a2403b94f9ca34b22150329cfee8bffe2ae49fd19878a58a798db023e3da1f47656ca301559f35d65f36f95326037338666ea96')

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
