# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=intel-gmmlib-legacy
pkgver=22.5.5
pkgrel=1
pkgdesc='Intel Graphics Memory Management Library (legacy platforms)'
arch=('x86_64')
url='https://github.com/intel/gmmlib/'
license=('MIT')
depends=(
    'glibc'
    'libgcc'
    'libstdc++')
makedepends=(
    'cmake')
provides=("intel-gmmlib=${pkgver}" 'gmmlib')
conflicts=('intel-gmmlib' 'gmmlib')
replaces=('gmmlib')
options=('!emptydirs')
source=("https://github.com/intel/gmmlib/archive/intel-gmmlib-${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('08db696071510b7e03aa2d9fb7375c6c35f7c327ecd6747424c664c622bb4377')

build() {
    cmake -B build -S "gmmlib-intel-gmmlib-${pkgver}" \
        -G 'Unix Makefiles' \
        -DCMAKE_BUILD_TYPE:STRING='Release' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DCMAKE_POLICY_VERSION_MINIMUM:STRING='3.5.0' \
        -DRUN_TEST_SUITE:BOOL='ON' \
        -Wno-author
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -D -m644 "gmmlib-intel-gmmlib-${pkgver}/LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
