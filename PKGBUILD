# Maintainer: Benson Muite <benson_muite at emailplus dot org>


pkgname=python-enamlx
_pkg=enamlx
epoch=
pkgver=0.6.4
pkgrel=2
pkgdesc='Additional Qt Widgets for Enaml'
arch=(any)
url=https://github.com/frmdstryr/enamlx
license=(MIT)
depends=(python python-enaml)
depends+=(python-numpy)
makedepends=(
	'python-build'
	'python-installer'
	'python-setuptools'
	'python-setuptools-scm'
	'python-wheel')
optdepends=()
checkdepends=()
source=("https://github.com/frmdstryr/enamlx/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8300235c9e074c031102c8412bff10d8dece9de024e00cd2a8008675b88a86ec')

build() {
	cd "$_pkg-$pkgver"
	python -m build --wheel --no-isolation
}

package() {
	cd "$_pkg-$pkgver"
	PYTHONHASHSEED=0 python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

