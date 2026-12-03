# Maintainer: nVjhNFGQWoBQEthk
# based on non-git package by
# Daniel M. Capella <polyzen@archlinux.org>
# Victor Häggqvist <aur@snilius.com>

_pkgname=python-pyfiglet
_name=${_pkgname#python-}
pkgname=$_pkgname-git
pkgver=v1.0.4.r4.g255827e
pkgrel=1
pkgdesc='Pure-python FIGlet implementation'
url=https://github.com/pwaller/pyfiglet
license=(MIT)
arch=(any)
depends=(python)
provides=($_pkgname)
conflicts=($_pkgname)
makedepends=(
	git
	python-build
	python-installer
	python-setuptools
	python-wheel
)
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
	cd "$_name"
	git describe --long --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}
build() {
	cd "$_name"
	mkdir -p pyfiglet/fonts
	cp pyfiglet/fonts-standard/* pyfiglet/fonts
	cp pyfiglet/fonts-contrib/* pyfiglet/fonts
	python -m build --wheel --skip-dependency-check --no-isolation
}

package() {
	local site_packages=$(python -c "import site; print(site.getsitepackages()[0])")
	install -d "$pkgdir"/usr/share/licenses/$pkgname
	ln -s "$site_packages"/"$_name"-$pkgver.dist-info/licenses/LICENSE \
	   "$pkgdir"/usr/share/licenses/$pkgname

	cd "$_name"
	python -m installer --destdir="$pkgdir" dist/*.whl
}
