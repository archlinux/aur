# Contributor: redponike <proton (dot) me>
# Contributor: Marcell Meszaros < marcell.meszaros AT runbox.eu >
# Contributor: Ray Ganardi <rayganardi [at] gmail [dot] com>
# Contributor: Andres F. Urquijo <alfagalileox@gmail.com>
# Contributor: Sebastian Krämer <basti.kr@gmail.com>

pkgname=python-qutip
pkgver=5.4.0
pkgrel=1
pkgdesc="Open-source software for simulating the dynamics of open quantum systems"
arch=(x86_64 aarch64)
url='https://github.com/qutip/qutip'
license=(BSD-3-Clause)
depends=(
    glibc
    libgcc libgcc_s.so
    python
    python-numpy
    # python-packaging
    python-scipy
)
makedepends=(
    cython
    meson-python
    python-build
    python-installer
    python-setuptools
    python-wheel
)
checkdepends=(
    ipython
    python-ipyparallel
    python-pytest
    python-matplotlib
)
optdepends=(
    'cython: Runtime complilation support'
    'ipython: Interactive REPL support'
    'psutils: PostScript support'
    'python-cvxopt: Convex optimization support'
    'python-cvxpy: Convex optimization support'
    'python-ipyparallel: Parallel interactive computing'
    'python-matplotlib: graphical output support'
    'texlive-bin: Optional, Needed if using LaTeX in figures.'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
b2sums=('6aec99e7f040d60c0dd36a0ba95930934be6145d1b06ba1ec1e34a4cf555a65290fd83cb05a36c751dcc485e1d78137c42f5514b5be2405bd8ccfdb4cd54d641')

build() {
    cd "qutip-$pkgver"
    python -m build --wheel --no-isolation
}

check() {
    cd "qutip-$pkgver"
    python -m venv --system-site-packages test-env
    test-env/bin/python -m installer dist/*.whl
    test-env/bin/python -P -m pytest tests -k "not slow"
}

package() {
    cd "qutip-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 LICENSE.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
}
