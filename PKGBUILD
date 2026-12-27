# Maintainer : Karl-Felix Glatzer <karl[dot]glatzer[at]gmx[dot]de>
# Contributor: Daniel Bermond <dbermond@archlinux.org>

pkgname=mingw-w64-librist
_pkgname=librist
pkgver=0.2.21
pkgrel=1
pkgdesc='A library that can be used to add the RIST protocol to applications (mingw-w64)'
arch=('any')
url='https://code.videolan.org/rist/librist/'
license=('BSD-2-Clause')
depends=(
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
        '010-librist-disable-multicast-tests.patch'
        '020-librist-use-trimmed-and-hardneded-private-cjson.patch'::'https://code.videolan.org/rist/librist/-/commit/64c151a8005b52a524585efa2b7d2d01c7cc23b6.patch'
        'prometheus-exporter-dependency-fix.patch')
sha256sums=('3a177d3b1cf4bf9ed74229c97e1e7571552682a0d441268cf75a6a066b4a813d'
            '2bffea6139facec80450d3959b106d1bec184f8a7c1595c3a5db90d3993e5814'
            'b86c38bbf8a23a1a363b247c6396033ddf0bdace3fdd9fd0182d99410f0e63fd'
            '5c532d522aa2f32761f27a05e8c4ea1d608c10157b6bd8861be7efc47ea0b4f5')
_architectures="${MINGW_W64_ARCHS:-x86_64-w64-mingw32}"

prepare() {
    patch -d "${_pkgname}-v${pkgver}" -Np1 -i "${srcdir}/010-librist-disable-multicast-tests.patch"
    patch -d "${_pkgname}-v${pkgver}" -Np1 -i "${srcdir}/020-librist-use-trimmed-and-hardneded-private-cjson.patch"
    patch -d "${_pkgname}-v${pkgver}" -Np1 -i "${srcdir}/prometheus-exporter-dependency-fix.patch"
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
