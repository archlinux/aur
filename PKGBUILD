# Maintainer: Carlos Aznarán <caznaranl@uni.pe>
_base=nodepy
pkgname=python-${_base}
pkgdesc="Analysis of initial value ODE solvers"
pkgver=1.2.0
pkgrel=1
arch=(any)
url="https://github.com/ketch/${_base}"
license=(BSD-3-Clause-Modification)
depends=(python-matplotlib python-sympy)
makedepends=(python-build python-installer python-setuptools python-wheel)
source=(https://pypi.org/packages/source/${_base::1}/${_base}/${_base}-${pkgver}.tar.gz)
sha512sums=('b8b42a17d4b82a560731bbeb07804809a00045e2cca8b1486ac5f9345e2d82a3d788b61839941e60fa045967ceb4fad2cf1a166b99ed0aff42a3587656cd49c6')

build() {
  cd ${_base}-${pkgver}
  python -m build --wheel --skip-dependency-check --no-isolation
}

package() {
  cd ${_base}-${pkgver}
  PYTHONPYCACHEPREFIX="${PWD}/.cache/cpython/" python -m installer --destdir="${pkgdir}" dist/*.whl
}
