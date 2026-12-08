# Maintainer: Carlos Aznarán <caznaranl@uni.pe>
_base=jacobi
pkgname=python-${_base}
pkgdesc="Compute numerical derivatives"
pkgver=0.10.1
pkgrel=1
arch=(any)
url="https://github.com/HDembinski/${_base}"
license=(MIT)
depends=(python-numpy)
makedepends=(python-build python-installer python-setuptools-scm python-wheel)
checkdepends=(python-pytest-benchmark)
source=(${_base}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz)
sha512sums=('a5757e88ddb6e4ea5789505c9ef079885ac497415c63f7387fa8b79f3a74871690ebf847a5c254a65a9304dd57c5fa7063c99e05477994a2f8e2a5ee5ebfd834')

build() {
  cd ${_base}-${pkgver}
  export SETUPTOOLS_SCM_PRETEND_VERSION=${pkgver}
  python -m build --wheel --skip-dependency-check --no-isolation
}

check() {
  cd ${_base}-${pkgver}
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -m pytest tests
}

package() {
  cd ${_base}-${pkgver}
  PYTHONPYCACHEPREFIX="${PWD}/.cache/cpython/" python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
