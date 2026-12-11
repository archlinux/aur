# Maintainer: Daniel Bershatsky <bepshatsky@yandex.ru>

pkgname=lean
pkgver=4.36.0
pkgrel=1
pkgdesc='Functional programming language and interactive theorem prover'
arch=('x86_64')
url='https://github.com/leanprover/lean4'
license=('Apache-2.0' 'MIT')
depends=('clang' 'curl' 'git' 'glibc' 'gmp>=6.3.0' 'libgcc' 'libstdc++' 'libuv' 'lld' 'make' 'openssl>=3')
makedepends=('ccache' 'cmake')
conflicts=('lean-elan')
options=('ccache' '!lto')
_commit=611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9
_stage0_tree=f95900a15a8de37521c8860587c50d738a53346d
_cadicalver=2.1.2
_mimallocver=3.4.5
_leantarver=0.1.20
_leantar="leantar-v$_leantarver-${arch[0]}-unknown-linux-musl"
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "cadical-$_cadicalver.tar.gz::https://codeload.github.com/arminbiere/cadical/tar.gz/refs/tags/rel-$_cadicalver"
        "mimalloc-$_mimallocver.tar.gz::https://codeload.github.com/microsoft/mimalloc/tar.gz/refs/tags/v$_mimallocver"
        "https://github.com/digama0/leangz/releases/download/v$_leantarver/$_leantar.tar.gz"
        'cmake-packaging.patch')
noextract=("cadical-$_cadicalver.tar.gz" "mimalloc-$_mimallocver.tar.gz")
sha256sums=('9057b59c21958c68b2052fb0411e575f8ed5479b7f931a219b86be7833602eaf'
            '292c2bb8d712d6d05fce3d3df63b922b8fa45e03974a79f7bae5bf68c284f131'
            '19a43af0645c57d348e729d5b31e23e912582911bb1047f795790834d3416221'
            '1789878731efbd6eb56515dbe511f7836547defde237cf5e4b29e78eaedaeb86'
            'SKIP')

prepare() {
    cd "$srcdir/lean4-$pkgver"
    patch -Np1 -i "$srcdir/cmake-packaging.patch"
}

build() {
    cd "$srcdir/lean4-$pkgver"
    cmake -S . -B build-aur -G 'Unix Makefiles' \
        -D CMAKE_C_COMPILER=/usr/bin/clang \
        -D CMAKE_C_COMPILER_LAUNCHER=/usr/bin/ccache \
        -D CMAKE_CXX_COMPILER=/usr/bin/clang++ \
        -D CMAKE_CXX_COMPILER_LAUNCHER=/usr/bin/ccache \
        -D STAGE0_CMAKE_C_COMPILER=/usr/bin/clang \
        -D STAGE0_CMAKE_CXX_COMPILER=/usr/bin/clang++ \
        -D CMAKE_INSTALL_PREFIX=/usr \
        -D LLVM=OFF \
        -D LEAN_CADICAL_ARCHIVE:FILEPATH="$srcdir/cadical-$_cadicalver.tar.gz" \
        -D LEAN_MIMALLOC_ARCHIVE:FILEPATH="$srcdir/mimalloc-$_mimallocver.tar.gz" \
        -D LEANTAR="$srcdir/$_leantar/leantar" \
        -D LAKE_LEAN_GITHASH="$_stage0_tree" \
        -D STAGE0_LAKE_LEAN_GITHASH="$_stage0_tree" \
        -D STAGE1_LEAN_RELEASE_GITHASH="$_commit" \
        -D STAGE1_LEAN_EXTRA_CXX_FLAGS="-ffile-prefix-map=\"$PWD/src\"=/usr/src/lean" \
        -D LEAN_EXTRA_LINKER_FLAGS=-fuse-ld=lld \
        -D STAGE0_LEAN_EXTRA_LINKER_FLAGS=-fuse-ld=lld \
        -D INSTALL_CADICAL=OFF \
        -D INSTALL_LICENSE=OFF
    cmake --build build-aur
}

package() {
    cd "$srcdir/lean4-$pkgver"

    DESTDIR="$pkgdir" cmake --install build-aur/stage1
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE LICENSES
    install -Dm644 build-aur/cadical/src/cadical/LICENSE "$pkgdir/usr/share/licenses/$pkgname/cadical.LICENSE"
    install -Dm644 build-aur/mimalloc/src/mimalloc/LICENSE "$pkgdir/usr/share/licenses/$pkgname/mimalloc.LICENSE"
}
