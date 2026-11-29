# Maintainer:

_pkgname="ymir-emu"
pkgname="$_pkgname-git"
pkgver=0.4.1.r116.g1526ade
pkgrel=1
pkgdesc="Sega Saturn emulator"
url="https://github.com/StrikerX3/Ymir"
license=('GPL-3.0-only')
arch=('x86_64')

depends=(
  hicolor-icon-theme
  libcurl.so
  libfmt.so
  liblz4.so
  librtmidi.so
  libzstd.so
  miniz
  sdl3
  vulkan-icd-loader
)
makedepends=(
  cmake
  git
  ninja

  cereal
  chrono-date
  cxxopts
  libngtcp2
  nlohmann-json
  tomlplusplus

  # vulkan backend
  directx-shader-compiler
  spirv-tools
  vulkan-headers
)

provides=("$_pkgname")
conflicts=("$_pkgname")

_pkgsrc="$_pkgname"
source=(
  "$_pkgsrc"::"git+$url.git"
  "neargye-semver"::"git+https://github.com/Neargye/semver.git#tag=v1.0.1"
)
sha256sums=(
  'SKIP'
  '16f7b5086b6223bf0aa057f198b77fe50672f279869f0914fddf53c1439319f0'
)

prepare() {
  cd "$_pkgsrc"
  git rm -r vcpkg
  git rm -r vendor/lz4/lz4
  git rm -r vendor/wil
  git rm -r vendor/SDL3/SDL
  git rm -r vendor/fmt
  git submodule update --init --recursive --depth=1

  # prevent wayland scaling bug
  sed -e '/int main/r /dev/stdin' -i apps/ymir-sdl3/src/main.cpp << 'END'
const char* disp = getenv("DISPLAY");
bool x11_supported = false;

int n = SDL_GetNumVideoDrivers();
for (int i = 0; i < n; i++) {
  const char* driver = SDL_GetVideoDriver(i);
  if (driver && strcmp(driver, "x11") == 0) {
    x11_supported = true;
    break;
  }
}

if (disp && *disp && x11_supported) {
  setenv("SDL_VIDEODRIVER", "x11", 0);
}
END

  # allow find modules; config may not exist
  sed -E -e '/find_package/s&\bCONFIG\b&&g' \
    -i apps/ymir-{sandbox,sdl3}/CMakeLists.txt

  # set location of cmake modules
  sed -e '1i list(APPEND CMAKE_MODULE_PATH "${CMAKE_SOURCE_DIR}/cmake")' -i CMakeLists.txt

  # add missing include
  sed -e '1a include_directories(${CMAKE_SOURCE_DIR}/../neargye-semver/include)' -i CMakeLists.txt

  # stb is header only
  sed -E -e '/find_package\(Stb/d' \
    -i apps/ymir-{sandbox,sdl3}/CMakeLists.txt

  # don't force libcurl_static
  sed -E -e 's&(CURL::libcurl)_static\b&\1&' \
    -i apps/ymir-{sandbox,sdl3}/CMakeLists.txt

  # don't force libzstd_static
  sed -E -e 's&(zstd::libzstd)_static\b&\1&' \
    -i vendor/libchdr/CMakeLists.txt

  # use system fmt
  sed -E -e '/fmt/Id' -i vendor/CMakeLists.txt
  sed -e '1i find_package(fmt REQUIRED GLOBAL)' -i vendor/CMakeLists.txt

  # use system sdl3
  sed -E -e '/SDL/d' -i vendor/CMakeLists.txt
  sed -e '1i find_package(SDL3 REQUIRED GLOBAL)' -i vendor/CMakeLists.txt

  # use system lz4
  sed -E -e '/lz4/d' -i vendor/CMakeLists.txt
  sed -e '1i find_package(LZ4 REQUIRED GLOBAL)' -i vendor/CMakeLists.txt

  # find module for lz4
  cat > cmake/FindLZ4.cmake << 'END'
find_path(LZ4_INCLUDE_DIR NAMES lz4.h)
find_library(LZ4_LIBRARY NAMES lz4)

include(FindPackageHandleStandardArgs)
find_package_handle_standard_args(LZ4 DEFAULT_MSG
  LZ4_LIBRARY LZ4_INCLUDE_DIR
)

if(LZ4_FOUND AND NOT TARGET lz4::lz4)
  add_library(lz4::lz4 UNKNOWN IMPORTED)
  set_target_properties(lz4::lz4 PROPERTIES
    IMPORTED_LOCATION "${LZ4_LIBRARY}"
    INTERFACE_INCLUDE_DIRECTORIES "${LZ4_INCLUDE_DIR}"
  )
endif()
END

  # find module for rtmidi
  cat > cmake/Findrtmidi.cmake << 'END'
find_path(RTMIDI_INCLUDE_DIR RtMidi.h
  PATH_SUFFIXES rtmidi
)
find_library(RTMIDI_LIBRARY NAMES rtmidi)

include(FindPackageHandleStandardArgs)
find_package_handle_standard_args(RtMidi DEFAULT_MSG
  RTMIDI_INCLUDE_DIR RTMIDI_LIBRARY
)

if(RTMIDI_FOUND)
  add_library(RtMidi::rtmidi UNKNOWN IMPORTED)
  set_target_properties(RtMidi::rtmidi PROPERTIES
    IMPORTED_LOCATION "${RTMIDI_LIBRARY}"
    INTERFACE_INCLUDE_DIRECTORIES "${RTMIDI_INCLUDE_DIR}"
  )
endif()
END

  local src
  for src in "${source[@]}"; do
    src="${src%%::*}"
    src="${src##*/}"
    src="${src%.zst}"
    if [[ $src == *.patch ]]; then
      printf '\nApplying patch: %s\n' "$src"
      patch -Np1 -F100 -i "${srcdir:?}/$src"
    fi
  done
}

pkgver() {
  cd "$_pkgsrc"
  git describe --long --tags --abbrev=7 --exclude='*[a-zA-Z][a-zA-Z]*' \
    | sed -E 's/^[^0-9]*//;s/([^-]*-g)/r\1/;s/-/./g'
}

build() {
  local _cmake_options=(
    -B build
    -S "$_pkgsrc"
    -G Ninja
    -DCMAKE_BUILD_TYPE=None
    -DCMAKE_INSTALL_PREFIX='/usr'
    -Wno-author

    -DYmir_ENABLE_DEVLOG=OFF
    -DYmir_ENABLE_IMGUI_DEMO=OFF
    -DYmir_ENABLE_IPO=OFF
    -DYmir_ENABLE_TESTS=$CHECKFUNC
    -DYmir_ENABLE_UPDATE_CHECKS=OFF
    -DYmir_EXTRA_INLINING=OFF

    -DYmir_DEV_BUILD=OFF
    -DYmir_VERSION_PRERELEASE=AUR

    # extra binaries
    -DYmir_ENABLE_SANDBOX=OFF
    -DYmir_ENABLE_YMDASM=OFF
  )

  # Edit /etc/makepkg.conf to enable AVX2
  if g++ -x c++ - $CXXFLAGS -o /dev/null &> /dev/null << 'END'
#include <immintrin.h>
int main() {
  __m256i v = _mm256_add_epi32(_mm256_set1_epi32(1), _mm256_set1_epi32(2));
  (void)v;
  return 0;
}
END
  then
    _cmake_options+=(-DYmir_AVX2=ON)
  else
    _cmake_options+=(-DYmir_AVX2=OFF)
  fi

  cmake "${_cmake_options[@]}"
  cmake --build build
}

package() {
  # binary
  install -Dm755 "build/apps/ymir-sdl3/ymir-sdl3" "$pkgdir/usr/bin/$_pkgname"

  # license
  install -Dm644 "$_pkgsrc/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"

  # icon
  install -Dm644 "$_pkgsrc"/apps/ymir-sdl3/res/ymir.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/$_pkgname.png"

  # launcher
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/$_pkgname.desktop" << END
[Desktop Entry]
Type=Application
Name=ymir
GenericName=$_pkgdesc
Comment=$_pkgdesc
Exec=$_pkgname
Icon=$_pkgname
StartupWMClass=$_pkgname
Terminal=false
Categories=Game;Emulator;
END
}
