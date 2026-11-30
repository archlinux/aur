# Maintainer: Martin Rys <https://rys.rs/contact>
pkgname=python-libaio
pkgver=0.9.5
pkgrel=1
pkgdesc="Pure Python library for playing sounds"
arch=('any')
url="https://github.com/vpelletier/python-libaio"
license=('LGPL-3.0-or-later')
depends=('libaio' 'python')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/vpelletier/python-libaio/archive/${pkgver}.tar.gz")
sha256sums=('274865f65c99b3cd8f14c2a77ef4627fcd82414dfa870974a2a462071b2fe418')

build() {
	cd "${pkgname}-${pkgver}"
	python -m build --wheel --no-isolation
}

package() {
	cd "${pkgname}-${pkgver}"
	PYTHONHASHSEED=0 python -m installer --destdir="${pkgdir}/" dist/*.whl
}
