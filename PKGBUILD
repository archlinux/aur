# Maintainer: Iyán Méndez Veiga <me (at) iyanmv (dot) com>
_pkgname=coheriq
pkgname=python-${_pkgname}
pkgver=0.2.0
pkgrel=1
pkgdesc="A dispatch decorator framework for QC and HPC"
arch=(any)
url=https://github.com/Qiskit/coheriq
license=(Apache-2.0)
depends=(python)
makedepends=(
    git
    python-build
    python-hatchling
    python-installer
)
checkdepends=(python-pytest)
source=($_pkgname::git+$url.git#tag=$pkgver)
b2sums=('7db3cf24d30f4288e9674cf00950be4c758843e01b87a8785b78e2b0cee457aa0b57fa2d69530e869bd005494dd65052784fd6d9973a884743d0cce0c4a4dcde')

build() {
    cd $_pkgname
    python -m build --wheel --no-isolation
}

check() {
    cd $_pkgname
    python -m venv --system-site-packages test-env
    test-env/bin/python -m installer dist/*.whl
    # Each test needs its own process: the domain registry is process-global.
    # Upstream uses pytest-forked, which doesn't work with pytest >= 9.2.
    # TODO: use python-pytest-forked and run pytest --forked when fixed upstream
    PYTHONPATH=test/spawn_isolation test-env/bin/python -P -m pytest -o addopts="" -p pytest_isolate_spawn --isolate
}

package() {
    cd $_pkgname
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE.txt "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}
