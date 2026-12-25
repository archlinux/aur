# Maintainer: holaguz <agustin dot catellani at gmail dot com>
# Co-maintainer: Nikita Goncarenko <nikeedev65 at gmail dot com>
pkgname=tlescope-git
pkgver=3.9.3.r3.g826f2a6
pkgrel=1
pkgdesc="TLEscope is a satellite visualization tool designed to transform Two-Line Element (TLE) sets into intuitive, interactive data."
arch=("x86_64")
url="https://github.com/aweeri/TLEscope"
license=("AGPL-3")
provides=("TLEscope")
conflicts=("${pkgname%-git}")
depends=(gcc libx11 libgl curl)
makedepends=(git make)
source=("$pkgname::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$pkgname"    
    git describe --long --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cd "$srcdir/$pkgname"
    make linux
}

package() {
    cd "$srcdir/$pkgname"
    make DESTDIR="$pkgdir/" install
}
