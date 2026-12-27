# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=turbosqueeze
pkgver=2.2
pkgrel=1
pkgdesc='Realtime multithreaded compression library for C/C++'
arch=('x86_64')
url='https://github.com/julienperriercornet/turbosqueeze/'
license=('MIT')
depends=(
    'glibc'
    'libgcc'
    'libstdc++')
makedepends=(
    'cmake')
source=("https://github.com/julienperriercornet/turbosqueeze/archive/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('c81bc05d4aa7a40e920ee197dc469be21dabca6a29fc655c5c34f2461f5b64de')

build() {
    cmake -B build -S "${pkgname}-${pkgver}" \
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
    install -D -m644 "${pkgname}-${pkgver}/turbosqueeze.h" -t "${pkgdir}/usr/include"
    install -D -m644 "${pkgname}-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
