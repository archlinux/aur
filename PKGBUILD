# Maintainer: kekmacska

_formattedname=QHexView
pkgname=qhexview
pkgver=5.1.4
pkgrel=1
pkgdesc='A versatile hexadecimal widget for Qt'
arch=('any')
license=('MIT')
url="https://github.com/Dax89/$_formattedname"
source=("https://github.com/Dax89/$_formattedname/archive/refs/tags/v$pkgver.tar.gz" "shared.patch")
depends=(qt6-base libglvnd)
makedepends=(cmake pkgconf git vulkan-headers)
provides=($pkgname)
sha256sums=('a35d26468c3ed08f30676013e28004cca3c6182b6ee63950b7d59c1a1051112d'
            'e3a0185b7168bdbd0810f26681f589c56578afa3cef896eef9ae1f7df2eedb9e')

prepare() {
    cd $srcdir/$_formattedname-$pkgver
    LC_ALL=C patch -Np1 -i "$srcdir/shared.patch"
}

build() {
    cd $srcdir/$_formattedname-$pkgver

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
        -Wp,-D_FORTIFY_SOURCE=3 -fPIC"

    # C++ flags
    BASE_CXXFLAGS="$BASE_CFLAGS -fno-rtti -fno-exceptions"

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
        -DBUILD_SHARED_LIBS=ON \
        -DQHEXVIEW_BUILD_EXAMPLE=OFF

    cmake --build build --parallel "$(nproc)"
}

package() {
    cd "$srcdir/$_formattedname-$pkgver"

    install -d "$pkgdir/usr/include"
    cp -r include/$_formattedname "$pkgdir/usr/include/"

    install -d "$pkgdir/usr/lib"
    cp build/lib$_formattedname.so "$pkgdir/usr/lib"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_formattedname/LICENSE"
}
