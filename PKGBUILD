# Maintainer: Antonio Bartalesi <antonio.bartalesi@gmail.com>

_name=pyhdbpp
_git_name=libhdbpp-python
pkgname=python-${_name}
pkgver=2.1.3
# upstream released 2.1.3 without tagging it
_commit=5d704feb1022bc75faaa58bb0e1627d7bff34797
pkgrel=1
pkgdesc="hdb++ python3 API"
arch=("any")
url="https://gitlab.com/tango-controls/hdbpp/${_git_name}"
license=("LGPL-3.0-or-later")
depends=(python-pytango python-numpy python-pymysql python-yaml)
optdepends=("python-psycopg2: for timescaledb")
makedepends=(python-build python-installer python-wheel python-setuptools)
source=("${_git_name}-${pkgver}.tar.gz::https://gitlab.com/tango-controls/hdbpp/${_git_name}/-/archive/${_commit}/${_git_name}-${_commit}.tar.gz")
sha256sums=("2c9cfe93f9c59cd723fb594741db23f85aa84588d6d0000706657326cdaf7d17")

build() {
  cd "${_git_name}-${_commit}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_git_name}-${_commit}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
}
