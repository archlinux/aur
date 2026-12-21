# Maintainer: Karl-Felix Glatzer <karl.glatzer@gmx.de>
# Contributor: Daniel Bermond <dbermond@archlinux.org>

pkgname=mingw-w64-avisynthplus
pkgver=3.7.6
pkgrel=2
pkgdesc='An improved version of the AviSynth frameserver (mingw-w64)'
arch=('any')
url='https://avs-plus.net/'
license=('GPL-2.0-or-later')
depends=('mingw-w64-crt')
options=(!strip !buildflags staticlibs !debug)
#optdepends=(
#    'mingw-w64-devil: for ImageSeq plugin'
#    'mingw-w64-soundtouch: for TimeStretch plugin'
#)
makedepends=(
    'mingw-w64-gcc'
    'mingw-w64-cmake'
#    'mingw-w64-devil'
    'mingw-w64-soundtouch'
    'mingw-w64-wine'
    'patchutils'
)
source=("https://github.com/AviSynth/AviSynthPlus/archive/v${pkgver}/avisynthplus-${pkgver}.tar.gz"
        '010-avisynthplus-fix-lto.patch'::'https://github.com/AviSynth/AviSynthPlus/commit/b37efbea3c65611db454dc515861f9ac38cf1537.patch'
        'avisynthplus.xml'
        'mingw.patch'
        'staticlib.patch'
        'fix-lto-2.patch')
sha256sums=('8c019a934189688e73fe1cd85e6768cc0bc120fe1f4a3310c889060283c9e083'
            'c1e0e91b8217407bde78e381c04a205325c8de2d074ac7feab9a3fdc7031b8e9'
            'c4b270a3df7fbe1c153400215169c4ae4cae3b7a8710c843393e3a6ed0fd8a3e'
            '241d327ab6729a6bec8246462718094525ec0718afd30ec8e99a12c8383a0b51'
            '801b86b5e5918dd6fa828ac5b46deb70c10de8406a9350ae041458af34de77f9'
            'fb0ae6d6b40e8d744af652a1da08c5590ad27c6708293786fc409dbb5f2e3167')
_architectures="${MINGW_W64_ARCHS:-x86_64-w64-mingw32}"

prepare() {
  filterdiff -x '*.txt' -x '*.rst' 010-avisynthplus-fix-lto.patch | patch -d "AviSynthPlus-${pkgver}" -Np1

  cd "${srcdir}/AviSynthPlus-${pkgver}"

  patch -Np1 -i "${srcdir}/mingw.patch"
  patch -Np1 -i "${srcdir}/staticlib.patch"
  patch -Np1 -i "${srcdir}/fix-lto-2.patch"

  # rename file so cmake adds required -msse4.1
  mv avs_core/convert/intel/convert_planar_sse.cpp avs_core/convert/intel/convert_planar_sse41.cpp
  mv avs_core/convert/intel/convert_bits_sse.cpp avs_core/convert/intel/convert_bits_sse41.cpp
}

build() {
  export LDFLAGS="$LDFLAGS -lssp"
  for _arch in ${_architectures}; do
   ${_arch}-cmake -B build-${_arch} -S "AviSynthPlus-${pkgver}" \
        -G 'Unix Makefiles' \
        -DCMAKE_BUILD_TYPE:STRING='None' \
	-DWITH_STATIC_LIB:BOOL='ON' \
	-DBUILD_SHIBATCH:BOOL='OFF' \
        -Wno-author
    cmake --build build-${_arch}
  done
}

package() {
  for _arch in ${_architectures}; do
    DESTDIR="$pkgdir" cmake --install build-${_arch}
    install -D -m644 "${srcdir}/avisynthplus.xml" -t "${pkgdir}/usr/${_arch}/share/mime/packages"

    mv "$pkgdir"/usr/${_arch}/lib/avisynth/*.dll "$pkgdir"/usr/${_arch}/bin/
    mv "$pkgdir"/usr/${_arch}/lib/avisynth/*.a "$pkgdir"/usr/${_arch}/lib/
    rmdir "$pkgdir"/usr/${_arch}/lib/avisynth

    ${_arch}-strip --strip-unneeded "${pkgdir}"/usr/${_arch}/bin/*.dll
    ${_arch}-strip -g "${pkgdir}"/usr/${_arch}/lib/*.a
  done
}
