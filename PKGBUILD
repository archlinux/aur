# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>

pkgname=jellex
pkgver=1.0.0
pkgrel=1
pkgdesc="TUI to filter JSON data with Python syntax"
arch=(any)
url="https://github.com/kellyjonbrazil/jellex"
license=(MIT)
depends=(jello python python-pygments python-prompt_toolkit)
makedepends=(python-build python-installer python-setuptools python-wheel)
checkdepends=(python-pytest)
changelog=CHANGELOG
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('e6dd329205647d7c0d6305af5ff610a9cbbd7af860e00e7b5c3001d92396d025')

build() {
	cd "$pkgname-$pkgver"
	python -m build --wheel --no-isolation
}

check() {
    cd "$pkgname-$pkgver"
    pytest -x
}

package() {
	cd "$pkgname-$pkgver"
	python -m installer --destdir "$pkgdir" dist/*.whl
	install -Dvm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
	local _site="$(python -c 'import site; print(site.getsitepackages()[0])')"
	install -dv "$pkgdir/usr/share/licenses/$pkgname/"
	ln -sv "$_site/$pkgname-$pkgver.dist-info/licenses/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/"
}
