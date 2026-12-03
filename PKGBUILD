# Maintainer: Andreas Baumann <mail@andreasbaumann.cc>

pkgname=lunduke-edit
pkgver=1.1.0
pkgrel=1
# upstream tags a Debian-style packaging revision on top of the release
_rev=1
pkgdesc="A light plain-text editor for the Lunduke Computer Operating System (LCOS)"
arch=('x86_64')
url="https://github.com/BryanLunduke/lunduke-edit"
license=('GPL-3.0-or-later')
depends=('gtkmm3' 'gtksourceviewmm3' 'libx11')
makedepends=('meson' 'ninja')
checkdepends=('xorg-server-xvfb')
source=("$pkgname-$pkgver-$_rev.tar.gz::$url/archive/refs/tags/v$pkgver-$_rev.tar.gz")
sha256sums=('4dc36d2fee537813d63e44acb1057007a7b5e900a618edf942a1b819e946a327')

build() {
	arch-meson "$pkgname-$pkgver-$_rev" build
	meson compile -C build
}

check() {
	xvfb-run meson test -C build --print-errorlogs
}

package() {
	meson install -C build --destdir "$pkgdir"
}
