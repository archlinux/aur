# Maintainer: Samueru-sama xdglawyer@outlook.com
pkgname=12to11-git
pkgver=0.1
pkgrel=1
pkgdesc="Tool for running Wayland applications on an X server"
arch=('x86_64')
url="https://github.com/fish4terrisa-MSDSM/12to11"
license=('GPL-3.0-or-later')
source=(
	"12to11::git+https://github.com/fish4terrisa-MSDSM/12to11.git"
)
sha256sums=(
	'SKIP'
)
makedepends=(git make)
provides=('12to11')
conflicts=('12to11')
depends=(
	wayland pixman libx11 libxi libxkbfile libglvnd
	libxrandr libxcb libdrm libxshmfence libxpresent libxcursor
)

pkgver() {
	cd "$srcdir/12to11"
	git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
	cd "$srcdir/12to11"
	make PREFIX=/usr ANALYZE=0
}

package() {
	cd "$srcdir/12to11"
	make PREFIX=/usr DESTDIR="$pkgdir/" install
}
