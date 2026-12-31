# Maintainer: Agil Mammadov <mammadovagil@proton.me>
pkgname=python-rclone-python
_pkgname=${pkgname#python-}
_name=rclone_python
pkgver=0.1.29
pkgrel=1
pkgdesc="A python wrapper for rclone."
arch=('any')
url="https://github.com/Johannes11833/rclone_python"
license=('MIT')
depends=(python python-rich rclone)
makedepends=(python-build python-installer python-wheel python-setuptools)
source=("$_name-$pkgver.tar.gz::https://github.com/Johannes11833/rclone_python/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('46125f9c3d031379ada713b17d32f5f7502898211ea1fcec61e197bcc453e72c')

build() {
	cd "$srcdir/$_name-$pkgver"
	python setup.py build
}

package() {
	cd "$srcdir/$_name-$pkgver"
	python setup.py install --root="$pkgdir" --optimize=1
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
