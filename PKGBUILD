# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_name="avisynthplus"
pkgname="lib32-${_name}"
pkgver=3.7.6
pkgrel=1
pkgdesc="An improved version of the AviSynth frameserver (32-bit)"
arch=(
  'x86_64'
)
url="https://avs-plus.net"
_url="https://github.com/AviSynth/AviSynthPlus"
license=(
  'GPL-2.0-or-later'
)
depends=(
  "${_name}>=${pkgver}"
  'lib32-gcc-libs'
  'lib32-glibc'
)
makedepends=(
  'lib32-devil'
  'lib32-soundtouch'

  'cmake'
  'patchutils'
)
optdepends=(
  'lib32-devil: for ImageSeq plugin'
  'lib32-soundtouch: for TimeStretch plugin'
)
provides=(
  'libavisynth.so'
)
_pkgsrc="${_url##*/}-${pkgver}"
source=(
  "${_url}/archive/refs/tags/v${pkgver}/${_pkgsrc}.tar.gz"
  "010-avisynthplus-fix-lto.patch::${_url}/commit/b37efbea3c65611db454dc515861f9ac38cf1537.patch?full_index=1"
)
sha256sums=('8c019a934189688e73fe1cd85e6768cc0bc120fe1f4a3310c889060283c9e083'
            'f7d47687a27b3c924025fb2ae3e46b0e971b1b422717d3bb601717e7954d5f41')

prepare() {
  cd "${srcdir}/${_pkgsrc}"
  filterdiff -x '*.txt' -x '*.rst' "${srcdir}/010-avisynthplus-fix-lto.patch" | patch -Np1
}

build() {
  export CFLAGS+=" -m32"
  export CXXFLAGS+=" -m32"
  export LDFLAGS+=" -m32"
  export PKG_CONFIG_PATH='/usr/lib32/pkgconfig'
  local cmake_options=(
    -B "${_pkgsrc}/build"
    -S "${_pkgsrc}"
    -G 'Unix Makefiles'
    -W no-author
    -D CMAKE_BUILD_TYPE:STRING='None'
    -D CMAKE_INSTALL_PREFIX:PATH='/usr'
    -D CMAKE_INSTALL_LIBDIR:PATH='lib32'
  )
  
  cd "${srcdir}"
  cmake "${cmake_options[@]}"
  cmake --build "${cmake_options[1]}"
}

# check() {
#   local ctest_exclude_regex=""
#   local ctest_options=(
#     --test-dir "${_pkgsrc}/build"
#     --output-on-failure
#     --parallel "$(nproc)"
#     --exclude-regex "${ctest_exclude_regex}"
#   )

#   cd "${srcdir}"
#   ctest "${ctest_options[@]}"
# }

package() {
  cd "${srcdir}"
  DESTDIR="${pkgdir}" cmake --install "${_pkgsrc}/build"

  cd "${pkgdir}/usr"
  rm -rf "bin" "include" "share"
}
