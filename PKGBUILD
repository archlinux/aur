# Maintainer: ORION MELAENO <midway64@proton.me>
# Contributor: Andrew Rabert <ar@nullsum.net>

pkgname=nuked-sc55
pkgver=final
pkgrel=1
pkgdesc='Roland SC-55 series emulation'
arch=('i686' 'x86_64')
license=('GPL-2.0-or-later')
url='https://github.com/nukeykt/Nuked-SC55'
depends=('rtmidi' 'sdl2')
makedepends=('cmake' 'git')
provides=('nuked-sc55')
conflicts=('nuked-sc55')
source=("git+https://github.com/nukeykt/Nuked-SC55.git#tag=${pkgver}")
sha256sums=('b225c764af03f808f6dc21d05d868152af1427711065a531e0cf0d8b2b0a4a71')

build() {
    cd "${srcdir}/Nuked-SC55"
    mkdir -p build
    cd build
    cmake \
        -DCMAKE_BUILD_TYPE='release' \
        -DCMAKE_INSTALL_PREFIX='/usr/' \
        -DCMAKE_SKIP_RPATH=1 \
        -DUSE_SYSTEM_RTMIDI=1 \
        ..
    cmake build .
}

package() {
    cd "${srcdir}/Nuked-SC55/build"
    DESTDIR="${pkgdir}" make install
    install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname" ../LICENSE
}
