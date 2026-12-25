# Maintainer: kekmacska

apever=1373
pkgname=sox_ng2-git
pkgver=15.1.2.r0.gffce444c
pkgrel=1
pkgdesc="the new line of development of SoX, the Swiss Army knife of command-line audio processing"
arch=('x86_64' 'aarch64')
url="https://codeberg.org/sox_ng/sox_ng2"
license=('GPL-2.0' 'BSD-3-Clause') # BSD-3-Clause bc vendored MAC
depends=('libid3tag' 'glslang' 'ffmpeg' 'vkfft' 'shaderc' 'volk' 'musepack' 'musepack-tools' 'libmpcdec' 'openmp' 'libpng'
        'fftw' 'libtool' 'libebur128' 'speexdsp' 'speex' 'spirv-tools' 'gsm' 'mpg123' 'zlib' 'lame' 'twolame' 'libvorbis'
        'opus' 'libogg' 'flac' 'opencore-amr' 'wavpack' 'ffmpeg' 'libsndfile' 'alsa-lib' 'libpulse' 'sndio'
)
makedepends=('git' 'make' 'cmake')
conflicts=('sox_ng2-bin')
provides=(sox sox_ng sox_ng2)
source=(
    "$pkgname::git+$url"
    "mac-sdk-${apever}.zip::https://monkeysaudio.com/files/MAC_${apever}_SDK.zip"
    "SoXMacLib.cmake"
)
sha256sums=('SKIP'
            '5d63001d69690e5f9459d319efe294ad53c8e3c51ab4352483d5e2cf3b500e65'
            '217cc5a299a2b36378ffbf409b2ce60b943f34c91a5fe54d53d6bf70ba8b6582')

pkgver() {
    cd "$srcdir/$pkgname"
    git describe --tags --long --always | sed -E 's/^v//; s/^sox_ng2\.//; s/([^-]*-g)/r\1/; s/-/./g'
}

prepare() {
    mkdir -p "$srcdir/mac-sdk/MAC"

    ln -sfn "$srcdir/Source/MACLib/APEDecompressCore.h" \
        "$srcdir/mac-sdk/MAC/APEDecompressCore.h"

    ln -sfn "$srcdir/Source/MACLib/APECompressCore.h" \
        "$srcdir/mac-sdk/MAC/APECompressCore.h"

    local sox_cmake="$srcdir/$pkgname/CMakeLists.txt"
    local sox_deps="$srcdir/$pkgname/cmake/SoxSystemDeps.cmake"

    sed -i \
        's@sox_find(ape HEADERS MAC/APEDecompressCore.h LIBS MAC INCLUDE_SUFFIXES MAC)@sox_find(ape HEADERS MAC/APEDecompressCore.h INCLUDE_SUFFIXES MAC)@' \
        "$sox_deps"

    # Load the SDK integration after creating the SoX object library.
    if ! grep -qF 'include("${MAC_SDK_ROOT}/SoXMacLib.cmake")' "$sox_cmake"; then
        sed -i \
            '/^set_target_properties(libsox_ng2_objects PROPERTIES POSITION_INDEPENDENT_CODE ON)$/a\
include("${MAC_SDK_ROOT}/SoXMacLib.cmake")' \
            "$sox_cmake"
    fi
}

build() {
    cd "$srcdir/$pkgname"

    BASE_CFLAGS="-O3 -march=native -mtune=native \
    -falign-functions=32 -falign-loops=32 \
    -fno-math-errno -fno-trapping-math \
    -fno-semantic-interposition \
    -fomit-frame-pointer -fno-plt \
    -pipe -flto -Wall -Wno-unused \
    -fstrict-aliasing -fno-rtti \
    -fmerge-all-constants -ffunction-sections \
    -fdata-sections \
    -ftrivial-auto-var-init=zero \
    -fstack-protector-strong -fstack-clash-protection -fcf-protection \
    -fstrict-flex-arrays=3 \
    -Wp,-D_FORTIFY_SOURCE=3"

    # C++ flags
    BASE_CXXFLAGS="$BASE_CFLAGS"

    # Complete linker hardening
    BASE_LDFLAGS="-Wl,--icf=safe -Wl,--gc-sections -Wl,-O3 -Wl,-z,relro -Wl,-z,now -Wl,-z,noexecstack -Wl,-z,separate-code -flto -fno-plt"

    # Clang-only flags
    CLANG_EXTRA_CFLAGS="-fstrict-vtable-pointers -fno-asynchronous-unwind-tables"
    CLANG_EXTRA_CXXFLAGS="-fstrict-vtable-pointers"
    CLANG_EXTRA_LDFLAGS="-fuse-ld=lld"

    # Detect compiler
    if command -v clang >/dev/null 2>&1; then
        export CC=clang
        export CXX=clang++
        export AR=llvm-ar
        export RANLIB=llvm-ranlib
        export CFLAGS="$BASE_CFLAGS $CLANG_EXTRA_CFLAGS"
        export CXXFLAGS="$BASE_CXXFLAGS $CLANG_EXTRA_CXXFLAGS"
        export LDFLAGS="$BASE_LDFLAGS $CLANG_EXTRA_LDFLAGS"
    else
        export CC=gcc
        export CXX=g++
        export CFLAGS="$BASE_CFLAGS"
        export CXXFLAGS="$BASE_CXXFLAGS"
        export LDFLAGS="$BASE_LDFLAGS"
    fi

    cmake -B build -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_MANDIR=share/man \
        -DCMAKE_INSTALL_DATAROOTDIR=share \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DCMAKE_INSTALL_BINDIR=bin \
        -DCMAKE_INCLUDE_PATH="$srcdir/mac-sdk" \
        -DMAC_SDK_ROOT="$srcdir" \
        -DSOX_FEATURES=ON \
        -DWITH_OPENMP=ON

    cmake --build build --parallel "$(nproc)"
}

check() {
    cd "$srcdir/$pkgname/test"
    ./check.sh || true
}

package() {
    cd "$srcdir/$pkgname"

    DESTDIR="$pkgdir" cmake --install build

    # License
    install -Dm644 COPYING "$pkgdir/usr/share/licenses/${pkgname%-*}/LICENSE"
}
