# Maintainer: kekmacska

_gitname=Spindle
pkgname=spindle-git
pkgver=0.9.2.r0.gd90e8ac
pkgrel=1
pkgdesc='Native, cross-platform EPUB reader built with C++ and Qt'
arch=('any')
license=('Apache-2.0')
url='https://github.com/fukuyori/Spindle'
source=("git+$url.git" "system-miniz.patch")
depends=(qt6-base qt6-speech qt6-multimedia qt6-webengine qt6-webchannel qt6-positioning qt6-declarative miniz libglvnd)
makedepends=(cmake pkgconf git vulkan-headers svgo oxipng esbuild)
optdepends=('libspeechd: TTS' 'flite: TTS' 'piper-tts: TTS' 'ffmpeg: mp3/m4a export')
provides=(${pkgname%-*})
sha256sums=('SKIP'
            'd9e72bc439df6673071e43c49b26fb4e637dbf3b0a8f0003f16cc84aed0b7935')

pkgver() {
    cd $_gitname
    git describe --long --tags | sed -r 's/([^-]*-g)/r\1/;s/-/./g;s/v//g'
}

prepare() {
    cd $_gitname

    rm -rf third_party
    svgo . -r --multipass
    oxipng -o max -r -p -s -v -t "$(nproc)" -z --zi 100 --ziwi 10 --brute-level 5 --brute-lines 16 resources/${pkgname%-*}.png
    esbuild resources/reader.js --minify --allow-overwrite --outfile=resources/reader.js
    LC_ALL=C patch -Np1 -i "$srcdir/system-miniz.patch"
}

build() {
    cd $_gitname
    BASE_CFLAGS="-O3 -march=native -mtune=native \
    -falign-functions=32 -falign-loops=32 \
    -fno-math-errno -fno-trapping-math -ffast-math \
    -fno-semantic-interposition \
    -fomit-frame-pointer -fno-plt \
    -pipe -flto -Wall -Wno-unused \
    -fstrict-aliasing -fno-rtti -fno-exceptions \
    -fmerge-all-constants -ffunction-sections \
    -fdata-sections \
    -ftrivial-auto-var-init=zero \
    -fstack-protector-strong -fstack-clash-protection -fcf-protection \
    -fstrict-flex-arrays=3 \
    -Wp,-D_FORTIFY_SOURCE=3 \
    -I/usr/include/miniz"

    # C++ flags
    BASE_CXXFLAGS="$BASE_CFLAGS"

    # Complete linker hardening
    BASE_LDFLAGS="-Wl,--icf=safe -Wl,--gc-sections -Wl,-O3 -Wl,-z,relro -Wl,-z,now -Wl,-z,noexecstack -Wl,-z,separate-code -flto -fno-plt -lminiz"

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

    cmake -B build -S . -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_MANDIR=share/man \
        -DCMAKE_INSTALL_DATAROOTDIR=share \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DCMAKE_INSTALL_BINDIR=bin

    cmake --build build --parallel "$(nproc)"
}

package() {
    cd "$_gitname"

    DESTDIR="$pkgdir" cmake --install build
}
