# Maintainer: Dimitris Gerasimou <gerasimou.dev at posteo dot net>
pkgname=shade-git
_pkgname=shade
pkgver=r7.2ff9669
pkgrel=1
pkgdesc="Brightness of laptop panels, external monitors and keyboard backlights"
arch=(x86_64)
url="https://github.com/dimgerasimou/shade"
license=(GPL-3.0-or-later)
depends=(glibc systemd-libs)
makedepends=(git)
optdepends=('ddcutil: udev rule that gives access to external monitors')
options=(!debug)
provides=("$_pkgname")
conflicts=("$_pkgname")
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
