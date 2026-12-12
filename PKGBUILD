# Maintainer: workonfire <kolucki62@gmail.com>

_pkgname=stackslib
pkgname=python-stackslib
pkgver=1.2.0
pkgrel=1
pkgdesc="UNO card game engine and multiplayer server"
arch=('any')
url="https://github.com/workonfire/stackslib"
license=('GPL-3.0-or-later')
depends=('python' 'python-websockets')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling')
source=("${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('ac2341401daf5758d8877d325757ece22a036dd9b0de25bc82df06b4d7db7bbe')

build() {
	cd "$srcdir/${_pkgname}-${pkgver}"
	python -m build --wheel --no-isolation
}

package() {
	cd "$srcdir/${_pkgname}-${pkgver}"
	python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
}
