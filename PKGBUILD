# Maintainer: Donald Webster <fryfrog@gmail.com>
# Maintainer: Philip May <eniak.info@gmail.com>
# Maintainer: Gustavo Rehermann <rehermann6046@gmail.com>

pkgname=python-configparser
_pkgname=configparser
pkgver=7.3.0
pkgrel=1
pkgdesc="Backport of configparser from Python's stdlib."
arch=('any')
url='https://github.com/jaraco/configparser/'
license=('MIT')
depends=(
  'python'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-wheel'
  'python-setuptools-scm'
  'python-coherent-licensed'
  'git'
)
source=("git+https://github.com/jaraco/${_pkgname}.git#tag=v${pkgver}")
sha256sums=('59c286ab2533076b55854e66d7576920c9e60260dd909c18e368b1654396e11d')

build() {
	cd "${srcdir}/${_pkgname}"
	python -m build --wheel --no-isolation
}

package() {
	cd "${srcdir}/${_pkgname}"
	python -m installer --destdir="$pkgdir" dist/*.whl
}
