# Maintainer : Karl-Felix Glatzer <karl[dot]glatzer[at]gmx[dot]de>
# Contributor: Daniel Bermond <dbermond@archlinux.org>

pkgname=mingw-w64-librist
_pkgname=librist
pkgver=0.2.20
pkgrel=1
pkgdesc='A library that can be used to add the RIST protocol to applications (mingw-w64)'
arch=('any')
url='https://code.videolan.org/rist/librist/'
license=('BSD-2-Clause')
depends=(
    'mingw-w64-cjson'
    'mingw-w64-crt'
    'mingw-w64-libmicrohttpd'
    'mingw-w64-lz4'
    'mingw-w64-mbedtls')
options=(!strip !buildflags staticlibs !debug)
makedepends=(
    'mingw-w64-cmake'
    'mingw-w64-cmocka'
    'mingw-w64-gcc'
    'mingw-w64-meson'
    'mingw-w64-wine')
source=("https://code.videolan.org/rist/librist/-/archive/v${pkgver}/${_pkgname}-v${pkgver}.tar.bz2"
        '010-librist-disable-multicast-tests.patch')
sha256sums=('20a5cdce88ccaeab11cd8860c82c565472f21572705d9a476265c5148bf4aeb1'
            'ce3c9e6065c13287ec55168a16722969b8741eb312972b5f574907671a86d858')
_architectures="${MINGW_W64_ARCHS:-x86_64-w64-mingw32}"

prepare() {
    patch -d "${_pkgname}-v${pkgver}" -Np1 -i "${srcdir}/010-librist-disable-multicast-tests.patch"
}

build() {
    export NEED_WINE=1
    for _arch in ${_architectures}; do
        export CFLAGS+=" -isystem/usr/${_arch}/include/mbedtls"
        ${_arch}-meson build-${_arch} "${_pkgname}-v${pkgver}" --cmake-prefix-path="/usr/${_arch}lib/mbedtls/cmake" \
		--default-library both -D have_mingw_pthreads="true"
        meson compile -C build-${_arch}
    done
}

# TODO: investigate unexpected timeout of srp_unit
#check() {
#    for _arch in ${_architectures}; do
#        meson test -C build-${_arch}
#    done
#}

package() {
    for _arch in ${_architectures}; do
        meson install -C build-${_arch} --destdir "$pkgdir"
    done
    install -D -m644 "${_pkgname}-v${pkgver}/COPYING" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
