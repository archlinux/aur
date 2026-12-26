# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=igsc-legacy
pkgver=0.9.6
pkgrel=1
pkgdesc='Intel graphics system controller firmware update library (legacy platforms)'
arch=('x86_64')
url='https://github.com/intel/igsc/'
license=('Apache-2.0')
depends=(
    'glibc'
    'intel-metee'
    'systemd-libs')
makedepends=(
    'cmake'
    'systemd')
provides=("igsc=${pkgver}")
conflicts=('igsc')
source=("https://github.com/intel/igsc/archive/V${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('2c6440cb459ca897dc84e405f32a7e120c9fa0eb9038ea04319cc929ef58ec5c')

build() {
    cmake -B build -S "igsc-${pkgver}" \
        -G 'Unix Makefiles' \
        -DCMAKE_BUILD_TYPE:STRING='None' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DENABLE_WERROR:BOOL='OFF' \
        -Wno-author
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
