# Maintainer: Dimitris Gerasimou <gerasimou.dev at posteo dot net>
pkgname=loom-theme-git
_pkgname=loom
pkgver=r16.1d3a1d4
pkgrel=1
pkgdesc="Themes the whole desktop from one place, in dark and light"
arch=(x86_64)
url="https://github.com/dimgerasimou/loom"
license=(GPL-3.0-or-later)
depends=(glibc)
makedepends=(git)
optdepends=('hem-look: choose wallpapers and themes in a panel of the hem desktop shell')
options=(!debug)
provides=("$_pkgname-theme")
conflicts=("$_pkgname-theme" "$_pkgname")
source=("$_pkgname::git+$url.git")
sha256sums=(SKIP)

pkgver() {
	cd "$_pkgname"
	printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
	cd "$_pkgname"
	make PREFIX=/usr
}

package() {
	cd "$_pkgname"
	make PREFIX=/usr DESTDIR="$pkgdir" install
}
