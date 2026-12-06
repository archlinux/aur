# Maintainer: Carlos Aznarán <caznaranl@uni.pe>
_base=ambivalent
pkgname=python-${_base}
pkgdesc="Styles for Matplotlib"
pkgver=0.3.1
pkgrel=1
arch=(any)
url="https://github.com/saforem2/${_base}"
license=(MIT)
depends=(python-matplotlib python-seaborn python-requests python-colormaps)
makedepends=(python-build python-installer python-hatchling python-wheel)
checkdepends=(python-pytest)
source=(https://pypi.org/packages/source/${_base::1}/${_base}/${_base}-${pkgver}.tar.gz)
sha512sums=('467a06de44d746a7bc4c2fd929d4dfc366c13c6877a8936a1ddf4c859827d4499749a17b822766e0301ee480aed55c6294fb3b30f2e386c2e5d90e29feed5c4d')

build() {
  cd ${_base}-${pkgver}
  python -m build --wheel --skip-dependency-check --no-isolation
}

check() {
  cd ${_base}-${pkgver}
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -m pytest
}

package() {
  cd ${_base}-${pkgver}
  PYTHONPYCACHEPREFIX="${PWD}/.cache/cpython/" python -m installer --destdir="${pkgdir}" dist/*.whl
}
