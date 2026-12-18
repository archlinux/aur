# Maintainer: Oystein Sture <oysstu@gmail.com>
# Contributor:

pkgname=python-gpy
_name=GPy
pkgver=1.16.1
pkgrel=1
pkgdesc="Gaussian processes framework in python"
arch=("any")
license=("BSD")
url="https://github.com/SheffieldML/GPy"
depends=(
  'python'
  'python-six'
  'python-scipy'
  'python-numpy'
  'python-decorator'
  'python-climin-git'
)
optdepends=(
  'ipython'
  'jupyter-notebook'
  'python-h5py'
  'python-ipykernel'
  'python-ipywidgets'
  'python-jupyter_client'
  'python-matplotlib'
  'python-mpi4py'
  'python-mpi4py'
  'python-plotly'
  'python-sphinx'
)
makedepends=(
  'cython'
  'python-build'
  'python-installer'
  'python-poetry-core'
)
source=("https://github.com/SheffieldML/GPy/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('e86accb8470874ba194b6910484a37617c4f8e7371b9b2e3a47ccc490f650dd4')

prepare() {
    cd "GPy-${pkgver}"

    # Forcibly update cython for python 3+ (https://github.com/SheffieldML/GPy/issues/649)
    find . -name '*.pyx' -exec cython -v -3 {} \;
}

build() {
    cd "GPy-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "GPy-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE.txt "${pkgdir}/usr/share/licenses/python-gpy/LICENSE"
}
