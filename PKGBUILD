# Maintainer: kekmacska

pkgname=world
pkgver=1.0.1
pkgrel=1
pkgdesc='A high-quality speech analysis, manipulation and synthesis system'
arch=('x86_64' 'aarch64')
url="https://www.isc.meiji.ac.jp/~mmorise/world/english/"
license=('BSD-3-Clause')
depends=(cmake)
makedepends=(git)
provides=($pkgname)
source=("https://github.com/mmorise/World/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('7b4c261051db5813eebae5fc715773740b9df562691972196d1334dfa1520026395f2c94fdd6b0c0fecb831ca12d17f6858f5609ad3ad28dae5f610761c751c0')
_gitname="World-$pkgver"

prepare() {
    cd $_gitname
    sed -i -E 's/(add_library\(world(_tool)? )STATIC/\1SHARED/' CMakeLists.txt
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
    -fdata-sections -fPIC \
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

    cmake -B build \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DWORLD_BUILD_TESTS=ON \
        -Wno-author

    cmake --build build --parallel "$(nproc)"
}

package() {
    cd $_gitname

    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
