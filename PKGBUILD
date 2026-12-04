# Maintainer: Benson Muite <benson_muite at emailplus dot org>


pkgname=python-enamlx
_pkg=enamlx
epoch=
pkgver=0.6.6
pkgrel=1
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
sha256sums=('f4b588da95f6d53e77893a514af8db4dea7e292a9bc104b3e2ae1551bd9b383e')

build() {
	cd "$_pkg-$pkgver"
	python -m build --wheel --no-isolation
}

package() {
	cd "$_pkg-$pkgver"
	PYTHONHASHSEED=0 python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

