# Maintainer: kekmacska <kekmacska2@proton.me>
pkgname=turingcodec-git
pkgver=89.5d44bd7
pkgrel=1
pkgdesc="Turing HEVC codec by BBC (git version) with GCC16/Boost fixes"
arch=('x86_64')
url="https://github.com/bbc/turingcodec"
license=('GPL2')
depends=('boost')
makedepends=('git' 'cmake' 'make' 'pkgconf')
source=("git+https://github.com/bbc/turingcodec.git"
        "turingcodec-fixes.patch")
sha256sums=('SKIP'
            'd7b6894afdf9f3bb21964cde44b1e735840d4fb7261209137b9cc449f2ccfd74')

pkgver() {
    cd "$srcdir/turingcodec"
    printf "%s.%s" \
        "$(git rev-list --count HEAD)" \
        "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "$srcdir/turingcodec"
    patch -p1 -i "$srcdir/turingcodec-fixes.patch"
}

    # -fstrict-aliasing (which is automatically enabled at O2 and O3) causes segfaults

build() {
    cd "$srcdir/turingcodec"

    mkdir -p build/release
    cd build/release

    BASE_CFLAGS="-O3 -march=native -mtune=native \
    -falign-functions=32 -falign-loops=32 \
    -fno-math-errno -fno-trapping-math -ffast-math \
    -fno-semantic-interposition \
    -fomit-frame-pointer -fno-plt \
    -pipe -flto -Wall -Wno-unused \
    -fno-strict-aliasing \
    -fmerge-all-constants -ffunction-sections \
    -fdata-sections -fvisibility=hidden \
    -ftrivial-auto-var-init=zero \
    -fstack-protector-strong -fstack-clash-protection -fcf-protection \
    -fstrict-flex-arrays=3 \
    -Wp,-D_FORTIFY_SOURCE=3 \
    -fno-operator-names"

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
        export CXXFLAGS="$BASE_CXXFLAGS $CLANG_EXTRA_CXXFLAGS -std=gnu++11"
        export LDFLAGS="$BASE_LDFLAGS $CLANG_EXTRA_LDFLAGS"
    else
        export CC=gcc
        export CXX=g++
        export CFLAGS="$BASE_CFLAGS"
        export CXXFLAGS="$BASE_CXXFLAGS -std=gnu++11"
        export LDFLAGS="$BASE_LDFLAGS"
    fi

    cmake -DUSE_SYSTEM_BOOST=ON \
          -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
          -Wno-author \
          ../..

    make -j"$(nproc)" #2>&1 | tee build.log
}

package() {
    cd "$srcdir/turingcodec/build/release"

    # binaries
    install -Dm755 turing/turing "$pkgdir/usr/bin/turing"
    install -Dm755 havoc/havoc "$pkgdir/usr/bin/havoc"

    # pkgconfig
    if [[ -f turing.pc ]]; then
        install -Dm644 turing.pc "$pkgdir/usr/lib/pkgconfig/turing.pc"
    fi

    # headers
    install -d "$pkgdir/usr/include/turingcodec"
    cp -r "$srcdir/turingcodec/turing"/*.h "$pkgdir/usr/include/turingcodec/"
}
