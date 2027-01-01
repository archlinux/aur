# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Juanjo Gutierrez <juanjo at gutierrezdequevedo dot com>

pkgname=ucsim
pkgver=0.9.13
pkgrel=1
pkgdesc="Software simulator for microcontrollers"
arch=('x86_64' 'aarch64')
url="http://mazsola.iit.uni-miskolc.hu/~drdani/embedded/ucsim/"
license=('GPL-2.0-or-later')
depends=('libgcc' 'ncurses' 'libstdc++' 'glibc')
makedepends=('git' 'flex' 'bison' 'gcc' 'make')

source=("git+https://github.com/danieldrotos/${pkgname}.git#tag=${pkgname}-${pkgver}")
sha256sums=('b18ca49029db04a15f1c6f13ad04bb30c9fdb411a82d108ec288f184cba24aa5')

prepare() {
    cd "$pkgname"
    ./configure --prefix="/usr"
}

build() {
    cd "$pkgname"
    make
}

package() {
    cd "$pkgname"
    make DESTDIR="$pkgdir/" install
}

