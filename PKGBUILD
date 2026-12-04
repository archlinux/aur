# Maintainer: alcubierre-drive
pkgname=wlclick
pkgrel=1
pkgver=0.1
pkgdesc="A simple timed autoclicker for wayland"
arch=('any')
url="https://codeberg.org/lennart_klebl/wlclick"
license=('GPLv3')
depends=('wayland')
makedepends=('gcc' 'make')
source=("git+https://codeberg.org/lennart_klebl/${pkgname}.git")
md5sums=('SKIP')

prepare() {
    : Nothing
}

build() {
    cd "${srcdir}/${pkgname}"
    make
}

check() {
    : Nothing
}

package() {
    mkdir -p "$pkgdir/usr/bin/"
    cp "${srcdir}/${pkgname}/wlclick" "$pkgdir/usr/bin/wlclick"
}
