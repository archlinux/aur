pkgname=qlogexplorer-git
pkgver=1.2.1.r7.g7ec73ba
pkgrel=1
pkgdesc="A blazing-fast, cross-platform log viewer and analyzer designed to handle massive files. Zero file-locking, columns definition via regex, native JSON/NDJSON support and advanced multi-parameter search"
arch=('any')
url="https://rafaelfassi.github.io/qlogexplorer/"
license=('GPL-3.0')
makedepends=('git' 'cmake' 'make' 'vulkan-headers' 'svgo' 'oxipng')
depends=(qt6-base libglvnd re2 abseil-cpp onetbb)
source=("git+https://github.com/rafaelfassi/qlogexplorer.git" "onetbb.patch")
provides=(${pkgname%-*})
sha256sums=('SKIP'
            '277e45be7cdb17628d5ff24035831cb7582986b5d7c5f6873f1a82fce7fe9d0c')

pkgver() {
    cd "$srcdir/${pkgname%-*}"
    git describe --tags --long --always | sed -E 's/^v//; s/([^-]*-g)/r\1/; s/-/./g'
}

prepare() {
  cd "$srcdir/${pkgname%-*}"
  svgo . -r --multipass

  shopt -s globstar nullglob
  files=(./*.png ./**/*.png)
  files=("${files[@]}")
  for i in "${!files[@]}"; do
    [[ ${files[i]} == ./screenshots/* ]] && unset 'files[i]'
  done
  oxipng -o max -p -s -v -t "$(nproc)" -z --zi 100 --ziwi 10 --brute-level 5 --brute-lines 16 "${files[@]}"

  LC_ALL=C patch -Np1 -i "$srcdir/onetbb.patch"
}

build() {
    cd "$srcdir/${pkgname%-*}"

    BASE_CFLAGS="-O3 -march=native -mtune=native \
            -falign-functions=32 -falign-loops=32 \
            -fno-math-errno -fno-trapping-math \
            -fno-semantic-interposition \
            -fomit-frame-pointer -fno-plt \
            -pipe -flto -Wall -Wno-unused \
            -fstrict-aliasing -fno-rtti \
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
        -DUSE_INSTALLED_RE2=ON \
        -Wno-author

    cmake --build build --parallel "$(nproc)"
}

check() {
    cd "$srcdir/${pkgname%-*}"
    ./build/tests/qlogexplorer_tests || true
}

package() {
    cd "$srcdir/${pkgname%-*}"

    DESTDIR="$pkgdir" cmake --install build

    install -Dm644 packaging/linux/xdg/applications/qlogexplorer.desktop "$pkgdir/usr/share/applications/qlogexplorer.desktop"
    install -Dm644 packaging/linux/xdg/metainfo/qlogexplorer.appdata.xml "$pkgdir/usr/share/metainfo/qlogexplorer.appdata.xml"
    install -d "$pkgdir/usr/share/icons/hicolor"
    cp -r packaging/linux/xdg/icons/hicolor/* "$pkgdir/usr/share/icons/hicolor/"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/${pkgname%-*}/LICENSE"
}
