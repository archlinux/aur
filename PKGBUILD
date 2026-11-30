# Maintainer: Martin Rys <https://rys.rs/contact>
pkgname=python-functionfs
pkgver=0.9.1
pkgrel=1
pkgdesc="Pure Python library for playing sounds"
arch=('any')
url="https://github.com/vpelletier/python-functionfs"
license=('GPL-3.0-or-later')
depends=('python-libaio')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/vpelletier/python-functionfs/archive/${pkgver}.tar.gz")
sha256sums=('b11da5915a83c7645b93e4e01e98eef10969e55b9327e794aa982c66beaa45bc')

build() {
	cd "${pkgname}-${pkgver}"
	python -m build --wheel --no-isolation
}

package() {
	cd "${pkgname}-${pkgver}"
	PYTHONHASHSEED=0 python -m installer --destdir="${pkgdir}/" dist/*.whl
}
