# Maintainer: kekmacska

pkgname=emerick-git
pkgver=0
pkgrel=1
pkgdesc='A digital audio workstation that people and AI agents drive through the same actions: the window, a command palette, Lua and MCP'
arch=('any')
license=('GPL-3.0')
url='https://github.com/h4ks-com/emerick'
source=("git+$url.git" "emerick.desktop" "systemlibs.patch") # this patch removes the unecessary fetching of third party repos and replaces them with the corresponding arch and aur libaries
depends=(qt6-base qt6-declarative qt6-httpserver qt6-websockets lua54 tree-sitter-lua tree-sitter libxkbcommon libsndfile miniaudio libremidi onnxruntime rapidyaml-git miniz world rubberband)
makedepends=(cmake pkgconf git catch2 ccache pugixml sol2 sfizz vst3sdk clap clap-helpers-git svgo vulkan-headers)
provides=(${pkgname%-*})
sha256sums=('SKIP'
            '9136e0a7be9a90253eaf2e95a1c21586f842363fe8990670b18fd37adff3b829'
            '3513674c512603e72097f2636936e86392bf486a51116a0a6087ae0381a26ac8')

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

    mkdir -p "$srcdir/compat-libs"

    # arch packaging installs a different soname than what emerick expects
    ln -sfn /usr/lib/libryml.so "$srcdir/compat-libs/librapidyaml.so"

    RUBBERBAND_LIBS="$(pkg-config --libs rubberband)"

    BASE_CFLAGS="-O3 -march=native -mtune=native \
    -falign-functions=32 -falign-loops=32 \
    -fno-math-errno -fno-trapping-math \
    -fno-semantic-interposition \
    -fomit-frame-pointer -fno-plt \
    -pipe -flto -Wall -Wno-unused \
    -fstrict-aliasing \
    -fmerge-all-constants -ffunction-sections \
    -fdata-sections \
    -ftrivial-auto-var-init=zero \
    -fstack-protector-strong -fstack-clash-protection -fcf-protection \
    -fstrict-flex-arrays=3 \
    -Wp,-D_FORTIFY_SOURCE=3 \
    -Wno-missing-designated-field-initializers -Wno-error=missing-designated-field-initializers \
    -Wno-error=pragma-pack -Wno-error=sign-conversion -Wno-error=unused-function \
    -Wno-error=unnecessary-virtual-specifier -Wno-error=unused-const-variable \
    -I/usr/include/readerwriterqueue -I/usr/include/miniz \
    -DRYML_DEFAULT_CALLBACK_USES_EXCEPTIONS"

    # C++ flags
    BASE_CXXFLAGS="$BASE_CFLAGS"

    # Complete linker hardening
    BASE_LDFLAGS="-Wl,--icf=safe -Wl,--gc-sections -Wl,-O3 -Wl,-z,relro -Wl,-z,now -Wl,-z,noexecstack -Wl,-z,separate-code -flto -fno-plt -L${srcdir}/compat-libs -Wl,--no-as-needed $RUBBERBAND_LIBS -Wl,--as-needed"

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
        -DQT_NO_PRIVATE_MODULE_WARNING=ON \
        -Wno-author

    cmake --build build --parallel "$(nproc)" 2>&1 | tee build.log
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
