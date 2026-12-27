# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=turbosqueeze-git
pkgver=2.2.r3673.g60e071a
pkgrel=1
pkgdesc='Realtime multithreaded compression library for C/C++ (git version)'
arch=('x86_64')
url='https://github.com/julienperriercornet/turbosqueeze/'
license=('MIT')
depends=(
    'glibc'
    'libgcc'
    'libstdc++')
makedepends=(
    'cmake'
    'git')
provides=('turbosqueeze')
conflicts=('turbosqueeze')
source=('git+https://github.com/julienperriercornet/turbosqueeze.git')
sha256sums=('SKIP')

pkgver() {
    git -C turbosqueeze describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//'
}

build() {
    cmake -B build -S turbosqueeze \
        -G 'Unix Makefiles' \
        -DCMAKE_BUILD_TYPE:STRING='None' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -Wno-author
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -D -m755 build/sample/tsq -t "${pkgdir}/usr/bin"
    install -D -m644 build/libturbosqueeze.a -t "${pkgdir}/usr/lib"
    install -D -m644 turbosqueeze/turbosqueeze.h -t "${pkgdir}/usr/include"
    install -D -m644 turbosqueeze/LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
