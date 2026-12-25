# Maintainer: koh <koh@noreply.codeberg.org>

_pkgname="linuksweeper"
pkgname="$_pkgname-git"
exename="mswp"
pkgver=27cc4454
pkgrel=1
pkgdesc="a minimalist minesweeper clone for linux"
arch=('x86_64')
url="https://www.codeberg.org/koh/linuksweeper"
license=('AGPL-3.0-or-later')
depends=(raylib) # remove if you compiled raylib from source
makedepends=('git')

source=("${_pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
	cd "${_pkgname}"
	git rev-parse --short=8 HEAD
}

build() {
	cd "${_pkgname}"
	make
}

package() {
	cd "${_pkgname}"
	mkdir -p "$pkgdir/usr/bin/"
	make DESTDIR="$pkgdir/usr/bin/" install

	mkdir -p "$pkgdir/usr/share/licenses/${_pkgname}/"
	cp -a LICENSE_agpl3.0 "$pkgdir/usr/share/licenses/${_pkgname}/"
	cp -a LICENSE_cc0 "$pkgdir/usr/share/licenses/${_pkgname}/"
}
