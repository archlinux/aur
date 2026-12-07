# Maintainer: kekmacska

pkgname=emerick-git
pkgver=0
pkgrel=1
pkgdesc='A digital audio workstation that people and AI agents drive through the same actions: the window, a command palette, Lua and MCP'
arch=('any')
license=('GPL-3.0')
url='https://github.com/h4ks-com/emerick'
source=("git+$url.git" "emerick.desktop" "systemlibs.patch") # this patch removes the unecessary fetching of third party repos and replaces them with the corresponding arch and aur libaries
depends=(vulkan-headers qt6-base qt6-declarative qt6-httpserver qt6-websockets lua54 tree-sitter-lua tree-sitter libxkbcommon libsndfile miniaudio libremidi)
makedepends=(cmake pkgconf git catch2 ccache pugixml sol2 sfizz vst3sdk clap clap-helpers-git svgo)
provides=(${pkgname%-*})
sha256sums=('SKIP'
            '9136e0a7be9a90253eaf2e95a1c21586f842363fe8990670b18fd37adff3b829'
            '85323f3d3edb7d7c95fb23245c4d929bad7da8889e25af4e54b8830992e328c5')

pkgver() {
    cd ${pkgname%-*}
    git describe --long --tags | sed -r 's/([^-]*-g)/r\1/;s/-/./g;s/v//g'
}

prepare() {
    cd ${pkgname%-*}
    rm -rf cmake/Dependencies.cmake # we use arch's packages instead
    LC_ALL=C patch -Np1 -i "$srcdir/systemlibs.patch"

    svgo app/icons/${pkgname%-*}.svg -r --multipass
}

build() {
    cd ${pkgname%-*}
    BASE_CFLAGS="-O3 -march=native -mtune=native \
            -falign-functions=32 -falign-loops=32 \
            -fno-math-errno -fno-trapping-math \
            -fno-semantic-interposition \
            -fomit-frame-pointer -fno-plt \
            -pipe -flto -Wall -Wno-unused \
            -fstrict-aliasing -frtti \
            -fmerge-all-constants -ffunction-sections \
            -fdata-sections -fvisibility=hidden"

    BASE_CXXFLAGS="$BASE_CFLAGS -Wno-error=missing-designated-field-initializers -Wno-error=pragma-pack -Wno-error=sign-conversion -Wno-error=unnecessary-virtual-specifier -Wno-error=unused-const-variable"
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
        -DQT_NO_PRIVATE_MODULE_WARNING=ON \
        -Wno-author

    cmake --build build --parallel "$(nproc)"
}

check() {
    cd ${pkgname%-*}/build
    ctest --output-on-failure --timeout 20 || true
}

package() {
    cd "$srcdir/${pkgname%-*}"

    install -Dm755 build/app/emerick "$pkgdir/usr/bin/emerick"

    install -Dm644 app/icons/emerick.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/emerick.svg"

    install -Dm644 "$srcdir/emerick.desktop" "$pkgdir/usr/share/applications/emerick.desktop"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/emerick/LICENSE"
}
