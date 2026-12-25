# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=cs-signal
pkgver=2.0.1
pkgrel=1
pkgdesc='Library for thread aware signal/slot delivery'
arch=('x86_64')
url='https://www.copperspice.com/'
license=('BSD-2-Clause')
depends=(
    'glibc'
    'libgcc'
    'libstdc++')
makedepends=(
    'catch2'
    'cmake'
    'cs-libguarded')
source=("https://github.com/copperspice/cs_signal/archive/signal-${pkgver}/${pkgname}-${pkgver}.tar.gz"
        '010-cs-signal-catch2-v3-fix.patch')
sha256sums=('d619f8980259f328fbe62c856ba9c1db5a1e8d19fb314b4decbfd70f0e0787c8'
            'e9b67a326ac0f8e37d08f83cbc8e7af107ce2bf40615692294b57eb26a3577ae')

prepare() {
    patch -d "cs_signal-signal-${pkgver}" -Np1 -i "${srcdir}/010-cs-signal-catch2-v3-fix.patch"
}

build() {
    cmake -B build -S "cs_signal-signal-${pkgver}" \
        -G 'Unix Makefiles' \
        -DCMAKE_BUILD_TYPE:STRING='None' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DBUILD_TESTS:BOOL='ON' \
        -Wno-author
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -D -m644 "cs_signal-signal-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
