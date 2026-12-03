# Maintainer: Andreas Baumann <mail@andreasbaumann.cc>

pkgname=lundukecity
pkgver=1.1.0
pkgrel=1
# upstream tags a Debian-style packaging revision on top of the release
_rev=1
pkgdesc="A windowed city-building game (Micropolis engine) for the Lunduke Computer Operating System (LCOS)"
arch=('x86_64')
url="https://github.com/BryanLunduke/LundukeCity"
license=('GPL-3.0-or-later')
depends=('gtkmm3')
optdepends=('libpulse: sound effects')
makedepends=('meson' 'ninja')
checkdepends=('xorg-server-xvfb')
_srcdir="LundukeCity-$pkgver-$_rev"
source=("$pkgname-$pkgver-$_rev.tar.gz::$url/archive/refs/tags/v$pkgver-$_rev.tar.gz")
sha256sums=('a45c5e8e98d7a75326bd8625577247077783cc67f7fc03b0fc1b2606ea0c821e')

build() {
	arch-meson "$_srcdir" build
	meson compile -C build
}

check() {
	# argv_open: test assumes an in-tree tiles.png path; ui_round7: no D-Bus in chroot
	xvfb-run meson test -C build --print-errorlogs --exclude argv_open --exclude ui_round7
}

package() {
	meson install -C build --destdir "$pkgdir"
}
