# Maintainer: Anton Luka Šijanec <anton at šijanec dot eu>
_pkgbase=webvtt-py
pkgname=python-webvtt-py
pkgver=0.8.0
pkgrel=1
pkgdesc="Read, write and segment WebVTT caption files in Python"
arch=('any')
url="https://github.com/glut23/webvtt-py"
license=('MIT')
makedepends=(python-build python-installer python-wheel)
source=("${_pkgbase}-${pkgver}.tar.gz::https://github.com/glut23/${_pkgbase}/archive/${pkgver}.tar.gz")
sha512sums=('SKIP')
build() {
	cd webvtt-py-$pkgver
	python -m build --wheel --no-isolation
}
package() {
	cd webvtt-py-$pkgver
	python -m installer --destdir="$pkgdir" dist/*.whl
}
