# Maintainer: Iyán Méndez Veiga <me (at) iyanmv (dot) com>
_pkgname=ffsim
pkgname=python-${_pkgname}
pkgver=0.0.87
pkgrel=1
pkgdesc="Faster simulation of fermionic quantum circuits"
arch=(x86_64)
url=https://github.com/qiskit-community/ffsim
license=(Apache-2.0)
depends=(
    python-jax
    python-numpy
    python-opt_einsum
    python-pyscf
    python-scipy
)
makedepends=(
    git
    python-build
    python-installer
    python-maturin
)
optdepends=(
    'python-qiskit: Qiskit interoperability'
)
checkdepends=(
    python-pytest
    python-qiskit
)
source=($_pkgname::git+https://github.com/qiskit-community/$_pkgname#tag=v$pkgver)
b2sums=('7c9226d744199dfa50d04ad3657aa90076791ae62add1a136caa3011edc79277336ad13db1b69af72ec690fc97ac0a56774021c5c3a57dd4fbc82ddf154a31c8')

build() {
    cd $_pkgname
    python -m build --wheel --no-isolation
}

check() {
    cd $_pkgname
    python -m venv --system-site-packages test-env
    test-env/bin/python -m installer dist/*.whl
    test-env/bin/python -P -m pytest -o addopts="" tests/python
}

package() {
    cd $_pkgname
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}
