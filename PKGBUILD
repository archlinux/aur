# Maintainer: Julien Nicoulaud <julien.nicoulaud@gmail.com>

_pkgname='pytest-csv'
pkgname=("python-${_pkgname}")
pkgver=4.0.0
pkgrel=1
arch=('any')
license=('GPL-3.0-or-later')
pkgdesc='CSV output for pytest.'
url='https://github.com/nicoulaj/pytest-csv'
depends=('python>=3.11' 'python-pytest')
makedepends=('python-build' 'python-installer' 'python-hatchling')
source=("https://files.pythonhosted.org/packages/source/${_pkgname::1}/${_pkgname}/${_pkgname/-/_}-${pkgver}.tar.gz")
sha512sums=('d88363e1c4d4ea2656d8b0b1b435c9bb1872615dbc6d14e141f87e2f08068d9eda78c7e62fc057d021d3f89ce6eea3349a03bdf1399b17b3484dbf64d8cdde76')

build() {
  cd ${_pkgname/-/_}-${pkgver}
  python -m build --wheel --no-isolation
}

package() {
  cd ${_pkgname/-/_}-${pkgver}
  python -m installer --destdir="${pkgdir}" dist/*.whl
}
