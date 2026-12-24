# Maintainer: Dracomage <dracomage at disroot dot org>
# Contributor: Jonas Wunderlich <aur[at]03j[dot]de>
# Contributor: Markus Weimar <mail[at]markusweimar[dot]de>
# Contributor: Frank Phillips <frankalso[at]gmail[dot]com>

_pkgname=fatrace
pkgname=${_pkgname}-minimal
pkgver=0.20.0
pkgrel=1
pkgdesc="Reports file access events from running processes. Without powertop and python dependency; i.e. without the 'power-usage-report' script."
arch=('x86_64' 'aarch64' 'armv6l')
url="https://github.com/martinpitt/fatrace"
license=('GPL')
depends=(glibc)
provides=($_pkgname)
conflicts=($_pkgname)
source=(fatrace.tar.gz::https://github.com/martinpitt/fatrace/archive/${pkgver}.tar.gz
        Makefile.patch)
sha256sums=('242d17dbb7695b1011d97bd856f0756043e6ad73470d38aa0ae69a1df7a490eb'
            'db00a3ff25d4a01c0fa2dd00deac97ed715728c48e84728582e886c6093f8076')

prepare() {
    patch --directory="$_pkgname-$pkgver" --forward --strip=2 --input="${srcdir}/Makefile.patch"
}

build() {
    cd "$_pkgname-$pkgver"
    make
}

package() {
    cd "$_pkgname-$pkgver"
    make DESTDIR="$pkgdir/" install
}
