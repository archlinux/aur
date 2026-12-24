# Maintainer: Jose Riha <jose1711 gmail com>
# Contributor: dawn <crackofdusk at gmail ... com>
# Contributors: Profpatsch [https://bbs.archlinux.org/misc.php?email=68112]
#               ajs124
# Contributor: dos1

pkgname=performous-git
pkgver=1.3.1.r583.g1e3f68207
pkgrel=1
pkgdesc='A free game like "Singstar", "Rockband" or "Stepmania" (version from git)'
arch=('i686' 'x86_64')
url="http://performous.org"
license=('GPL-2.0-or-later')
depends=('aubio' 'boost-libs' 'cairo' 'ffmpeg' 'fmt' 'fontconfig' 'glib2' 'glibc' 'glibmm' 'icu' 'libepoxy' 'libgcc' 'libjpeg-turbo' 'libpng' 'librsvg' 'libstdc++' 'libwebp' 'libxml++2.6' 'openblas' 'opencv' 'pango' 'portaudio' 'portmidi' 'sdl2')
optdepends=('ttf-ms-fonts: Microsoft core fonts')
makedepends=('boost' 'cmake' 'cpp-httplib' 'git' 'glm' 'help2man' 'nlohmann-json' 'qrcodegen-cmake' 'spdlog')
checkdepends=('gtest')
provides=(performous)
conflicts=(performous)
source=($pkgname::"git+https://github.com/performous/performous.git"
        "git+https://github.com/performous/compact_enc_det.git")
md5sums=('SKIP'
         'SKIP')

pkgver() {
  cd "${srcdir}/${pkgname}"
  git describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  local cmake_options=(-B build -D CMAKE_INSTALL_PREFIX=/usr -D CMAKE_BUILD_TYPE=None -S $pkgname -W no-dev
    -D PERFORMOUS_WERROR=OFF -D BUILD_TESTS=ON
    # use the system libraries and the ced checkout from source=(), do not download anything
    -D SELF_BUILT_AUBIO=NEVER -D SELF_BUILT_JSON=NEVER -D SELF_BUILT_SPDLOG=NEVER -D SELF_BUILT_HTTPLIB=NEVER
    -D FETCHCONTENT_SOURCE_DIR_CED="$srcdir/compact_enc_det")
  cmake "${cmake_options[@]}"
  cmake --build build --verbose
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
}
