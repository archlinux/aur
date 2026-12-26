# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=igsc-git
pkgver=1.4.2.r0.gdbd2931
pkgrel=1
pkgdesc='Intel graphics system controller firmware update library (git version)'
arch=('x86_64')
url='https://github.com/intel/igsc/'
license=('Apache-2.0')
depends=(
    'glibc'
    'intel-metee'
    'systemd-libs')
makedepends=(
    'cmake'
    'git'
    'systemd')
provides=('igsc')
conflicts=('igsc')
source=('git+https://github.com/intel/igsc.git')
sha256sums=('SKIP')

pkgver() {
    git -C igsc describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^V//'
}

build() {
    cmake -B build -S igsc \
        -DCMAKE_BUILD_TYPE:STRING='None' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DENABLE_WERROR:BOOL='OFF' \
        -Wno-author
    make -C build
}

package() {
    make -C build DESTDIR="$pkgdir" install
}
