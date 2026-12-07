pkgname=aztek-git
pkgver=2.2446.0.r26.g93b087b4
pkgrel=1
pkgdesc="Modelling, UVs, rigging and animation that behaves like familiar 3D software. Rust core, Qt shell, Vulkan viewport, Python"
arch=('any')
url="https://github.com/srlegrand/Aztek"
license=('LGPL-3.0')
makedepends=('git' 'cmake' 'make' 'rustup' 'vulkan-headers' 'svgo' 'oxipng')
depends=(qt6-base python)
source=("git+$url.git" "pythonversion.patch")
sha256sums=('SKIP'
            'b4c16d3189f34ef252cffb9299a6079bc70a83f4ebbfce1db3d2b87041e4a2da')

pkgver() {
    cd "$srcdir/Aztek"
    git describe --tags --long --always | sed -E 's/^v//; s/([^-]*-g)/r\1/; s/-/./g'
}

prepare() {
  cd "$srcdir/Aztek"
  svgo . -r --multipass

  shopt -s globstar nullglob
  files=(./*.png ./**/*.png)
  files=("${files[@]}")
  for i in "${!files[@]}"; do
    [[ ${files[i]} == ./docs/* ]] && unset 'files[i]'
  done
  oxipng -o max -p -s -v -t "$(nproc)" -z --zi 100 --ziwi 10 --brute-level 5 --brute-lines 16 "${files[@]}"

  LC_ALL=C patch -Np1 -i "$srcdir/pythonversion.patch"
}

build() {
    cd "$srcdir/Aztek"

    BASE_CFLAGS="-O3 -march=native -mtune=native \
            -falign-functions=32 -falign-loops=32 \
            -fno-math-errno -fno-trapping-math \
            -fno-semantic-interposition \
            -fomit-frame-pointer -fno-plt \
            -pipe -flto -Wall -Wno-unused \
            -fstrict-aliasing -fno-exceptions \
            -fmerge-all-constants -ffunction-sections \
            -fdata-sections -fvisibility=hidden"

    BASE_CXXFLAGS="$BASE_CFLAGS"
    BASE_LDFLAGS="-Wl,--icf=safe -Wl,--gc-sections -Wl,-O3 -flto -fno-plt"

    # Clang-only flags
    CLANG_EXTRA_CFLAGS="-fstrict-vtable-pointers -fno-asynchronous-unwind-tables"
    CLANG_EXTRA_CXXFLAGS="$CLANG_EXTRA_CFLAGS"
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
        -Wno-author

    cmake --build build --parallel "$(nproc)"
}

package() {
    cd "$srcdir/Aztek"

    DESTDIR="$pkgdir" cmake --install build

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/aztek/LICENSE"
}
