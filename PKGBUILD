# Maintainer: Iyán Méndez Veiga <me (at) iyanmv (dot) com>
_name=qiskit-sqd
pkgname=python-$_name
pkgver=1.0.0
_sqd_hpc_commit=2cfc67c4c955dacec4aaa16dce1c1456ba4c2dba
pkgrel=1
pkgdesc="Sample-based Quantum Diagonalization"
arch=(x86_64)
url=https://github.com/Qiskit/qiskit-sqd
license=(Apache-2.0)
conflicts=(python-qiskit-addon-sqd)
replaces=(python-qiskit-addon-sqd)
depends=(
    libgcc
    libquadmath
    libstdc++
    python-coheriq
    python-jax
    python-jaxlib
    python-numpy
    python-pyscf
    python-qiskit
    python-scipy
)
makedepends=(
    git
    nanobind
    python-build
    python-installer
    python-scikit-build-core
)
# optdepends=(
#     'python-fulqrum'
#     'python-primme'
#     'python-sbd-eigensolver'
# )
checkdepends=(python-pytest)
source=(
    $_name::git+https://github.com/Qiskit/$_name.git#tag=$pkgver
    qiskit-sqd-hpc::git+https://github.com/Qiskit/qiskit-sqd-hpc.git#commit=$_sqd_hpc_commit
)
b2sums=('60e1299a82afae6674ba5c9e3f357dfb5222e804128a0d4d2cd062d1712cee0cd933a2c02da98f309424682a8930a67ae94cd2618e125eb30af06e84a614bd8b'
        'd15b2cfff80391cbe53065765417f7afb9381a85c96081730283b414723e8745c139817da7bdc87a7e32c09a1ba7b60a50ce82bb65bde1f3e2f9cd288e1077c6')

prepare() {
    cd $_name

    # Fail if upstream pins a different commit than we do
    [[ $(git rev-parse HEAD:deps/qiskit-sqd-hpc) == "$_sqd_hpc_commit" ]]

    rm -rf deps/qiskit-sqd-hpc
    ln -s "$srcdir"/qiskit-sqd-hpc deps/qiskit-sqd-hpc
}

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
