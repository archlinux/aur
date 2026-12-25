# Maintainer: aur.chaotic.cx
# Contributor: username227 <gfrank227 [at] gmail [dot] com>

## options
: ${_use_clang:=true}
: ${_use_sodeps:=false}

_pkgname="shadps4"
pkgname="$_pkgname"
pkgver=0.22.0
pkgrel=1
pkgdesc="Sony PlayStation 4 emulator"
url="https://github.com/shadps4-emu/shadPS4"
license=('GPL-2.0-or-later')
arch=('aarch64' 'x86_64')

depends=(
  'ffmpeg'
  'fmt'
  'freetype2'
  'libatomic'
  'libpng'
  'miniupnpc'
  'miniz'
  'openssl'
  'pugixml'
  'sdl3'
  'systemd-libs'
  'util-linux-libs'
  'xxhash'
  'zlib'
)
makedepends=(
  'boost'
  'cmake'
  'git'
  'half'
  'ninja'
  'nlohmann-json'
  'robin-map'
  'spirv-headers'
  'stb'
  'toml11'
  'vulkan-headers'
)

if [[ "${_use_clang::1}" == "t" ]]; then
  makedepends+=(
    'clang'
    'lld'
  )
fi

options=('!lto')

_pkgsrc="$_pkgname"
source=("$_pkgsrc"::"git+$url.git#tag=v.$pkgver")
sha256sums=('4a2c35d6732d19d9a1846883f24182dec83b8631b1ca9309c43718f0a1c2cbf6')

prepare() {
  cd "$_pkgsrc"
  git rm -r externals/date
  git rm -r externals/ext-boost
  git rm -r externals/ffmpeg-core
  git rm -r externals/fmt
  git rm -r externals/freetype
  git rm -r externals/glslang
  git rm -r externals/half
  git rm -r externals/json
  git rm -r externals/libpng
  git rm -r externals/libressl
  git rm -r externals/mesa-kosmickrisp
  git rm -r externals/miniupnp
  git rm -r externals/miniz
  git rm -r externals/pugixml
  git rm -r externals/robin-map
  git rm -r externals/sdl3
  git rm -r externals/stb
  git rm -r externals/toml11
  git rm -r externals/vulkan-headers
  git rm -r externals/xxhash
  git rm -r externals/zlib-ng
  git rm -r externals/zstd
  git submodule update --init --recursive --depth 1

  # force vendored
  sed -e '/find_package(ZArchive/d' -i CMakeLists.txt

  # allow any version
  sed -E -e '/find_package/s&(glslang) \S+ (CONFIG)&\1 \2&' -i CMakeLists.txt

  # use system openssl
  sed -e 's&LibreSSL.*MODULE&OpenSSL CONFIG&' -i CMakeLists.txt

  # respect system build flags
  sed -E -e '/march/d' -i CMakeLists.txt

  # set version info
  sed -E -e 's&@APP_IS_RELEASE@&true&' \
    -e 's&@APP_VERSION@&'"${pkgver:?}&" \
    -i src/common/scm_rev.cpp.in

  sed -E -e 's&(fmt::format)\("shadPS4 v&\1("shadPS4 &' \
    -i src/emulator.cpp
}

build() {
  if [[ "${_use_clang::1}" == "t" ]]; then
    export CC=clang CXX=clang++ LDFLAGS+=" -fuse-ld=lld"
  fi

  # no longer buildable with pure v1
  export CFLAGS+=" -msse4.1 -DNDEBUG"
  export CXXFLAGS+=" -msse4.1 -DNDEBUG"

  # silence warnings
  #export CXXFLAGS+=' -Wno-deprecated-declarations'

  local _cmake_options=(
    -B build
    -S "$_pkgsrc"
    -G Ninja
    -DCMAKE_BUILD_TYPE=None
    -DCMAKE_INSTALL_PREFIX='/usr'
    -DCMAKE_SKIP_RPATH=ON
    -DBUILD_TESTING=OFF
    -Wno-author

    -DENABLE_SYSTEM_LIBRARIES=ON
    -DENABLE_UPDATER=OFF
    -DSIRIT_USE_SYSTEM_SPIRV_HEADERS=ON
    -DTRACY_ENABLE=OFF
  )

  cmake "${_cmake_options[@]}"
  cmake --build build
}

package() {
  if [[ "${_use_sodeps::1}" == "t" ]]; then
    eval "depends+=(
      libatomic.so
      libavcodec.so
      libavformat.so
      libavutil.so
      libcrypto.so
      libfmt.so
      libfreetype.so
      libminiupnpc.so
      libpng16.so
      libssl.so
      libswresample.so
      libswscale.so
      libudev.so
      libuuid.so
      libxxhash.so
      libz.so
      libzstd.so
    )"
  fi

  install -Dm755 build/shadps4 "$pkgdir/usr/bin/${_pkgname}"
}
