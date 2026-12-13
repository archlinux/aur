# Maintainer: willemw <willemw12@gmail.com>

pkgname=tuituirss-git
pkgver=0.2.0.r0.gec518f9
pkgrel=1
pkgdesc='Tiny Tiny RSS (tt-rss) TUI client'
arch=(any)
url=https://github.com/volkadav/tuituirss
license=(MIT)
depends=(git jansson ncurses)
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=("$pkgname::git+$url.git")
sha512sums=('SKIP')

pkgver() {
  git -C $pkgname describe --long --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  make -C $pkgname HARDEN_CFLAGS=
}

check() {
  make -C $pkgname HARDEN_CFLAGS= test
}

package() {
  make -C $pkgname PREFIX=/usr DESTDIR="$pkgdir" install
}
