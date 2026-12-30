# Maintainer: kekmacska

_gitname=FLAC-Studio
pkgname=flac-studio-git
pkgver=1.1.0.r0.g7672c3f
pkgrel=1
pkgdesc='Lossless audio converter with PCM verification, FLAC and tag editing and playback'
arch=('x86_64')
license=('MIT')
url='https://github.com/Kaido-MSVC/FLAC-Studio'
source=("git+$url.git" "win-to-linux.patch" "${pkgname%-*}.desktop")
depends=(qt6-base qt6-multimedia libglvnd flac)
makedepends=(cmake git vulkan-headers svgo oxipng)
provides=(${pkgname%-*})
sha256sums=('SKIP'
            '25f02dea79e5269eb7ad951fb51405785047d989301a54eeab417d55dd5627fa'
            'ac9cd6ecb62a1a9b1c475e49c66801ce4533cd58f2bc3a21828ac4a74e2d246e')

pkgver() {
    cd $_gitname
    git describe --long --tags | sed -r 's/([^-]*-g)/r\1/;s/-/./g;s/v//g'
}

prepare() {
    cd $_gitname

    svgo . -r --multipass
    oxipng -o max -r -p -s -v -t "$(nproc)" -z --zi 100 --ziwi 10 --brute-level 5 --brute-lines 16 assets/
    LC_ALL=C patch -Np1 -i "$srcdir/win-to-linux.patch"
}

build() {
    cd $_gitname
    BASE_CFLAGS="-O3 -march=native -mtune=native \
    -falign-functions=32 -falign-loops=32 \
    -fno-math-errno -fno-trapping-math \
    -fno-semantic-interposition \
    -fomit-frame-pointer -fno-plt \
    -pipe -flto -Wall -Wno-unused \
    -fstrict-aliasing \
    -fmerge-all-constants -ffunction-sections \
    -fdata-sections -fvisibility=hidden \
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

    cmake -B build -S . -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_MANDIR=share/man \
        -DCMAKE_INSTALL_DATAROOTDIR=share \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DCMAKE_INSTALL_BINDIR=bin

    cmake --build build --parallel "$(nproc)"
}

check() {
    cd $_gitname/build/bin
    ./studio_dependency_test
}

package() {
    cd "$_gitname"

    # License
    install -Dm644 LICENSE \
        "$pkgdir/usr/share/licenses/${pkgname%-*}/LICENSE"

    # Application icons
    install -Dm644 assets/studio.svg \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/studio.svg"

    for size in 16 32 256; do
        install -Dm644 "assets/studio-$size.png" \
            "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/studio.png"
    done

    # Executables
    install -Dm755 build/bin/FLACStudio \
        "$pkgdir/usr/bin/FLACStudio"

    install -Dm755 build/bin/*"${pkgname%-*}"-cli \
        -t "$pkgdir/usr/bin/"

    # Desktop entry
    install -Dm644 "$srcdir/flac-studio.desktop" \
        "$pkgdir/usr/share/applications/flac-studio.desktop"
}
