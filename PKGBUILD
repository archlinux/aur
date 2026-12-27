# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=tpde-git
pkgver=r1188.g0f48fc6
pkgrel=1
pkgdesc='A framework for writing baseline compiler back-ends in C++ (git version)'
arch=('x86_64')
url='https://github.com/tpde2/tpde/'
license=('Apache-2.0 WITH LLVM-exception' 'CC0-1.0')
depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'llvm-libs')
makedepends=(
    'clang'
    'cmake'
    'git'
    'llvm'
    'python')
provides=('tpde')
conflicts=('tpde')
source=('git+https://github.com/tpde2/tpde.git'
        'git+https://github.com/gabime/spdlog.git'
        'git+https://github.com/Taywee/args.git'
        'git+https://github.com/aengelke/fadec.git'
        'git+https://github.com/aengelke/disarm.git'
        'git+https://github.com/jothepro/doxygen-awesome-css.git'
        '010-tpde-disable-werror.patch')
sha256sums=('SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'd6e050315217a3e7b5eb521eea953eaf7acd6a48b2be356b6994bff1be02d0ed')

prepare() {
    git -C tpde submodule init
    git -C tpde config --local submodule.tp/spdlog.url "${srcdir}/spdlog"
    git -C tpde config --local submodule.deps/args.url "${srcdir}/args"
    git -C tpde config --local submodule.deps/fadec.url "${srcdir}/fadec"
    git -C tpde config --local submodule.deps/disarm.url "${srcdir}/disarm"
    git -C tpde config --local submodule.deps/doxygen-awesome-css.url "${srcdir}/doxygen-awesome-css"
    git -C tpde -c protocol.file.allow='always' submodule update
    
    patch -d tpde -Np1 -i "${srcdir}/010-tpde-disable-werror.patch"
}

pkgver() {
    ( set -o pipefail
        git -C tpde describe --tags --long --abbrev='7' 2>/dev/null | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//' ||
        printf 'r%s.g%s' "$(git -C tpde rev-list --count HEAD)" "$(git -C tpde rev-parse --short='7' HEAD)"
    )
}

build() {
    export CFLAGS+=' -DNDEBUG -ffat-lto-objects'
    export CXXFLAGS+=' -DNDEBUG -ffat-lto-objects'
    cmake -B build -S tpde \
        -G 'Unix Makefiles' \
        -DCMAKE_BUILD_TYPE:STRING='None' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -Wno-author
    cmake --build build
}

check() {
    cmake --build build --target check-tpde
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -D -m644 tpde/LICENSES/LLVM-exception.txt -t "${pkgdir}/usr/share/licenses/${pkgname}"
    rm "${pkgdir}/usr"/{include/{disarm,fadec}*,lib/lib{disarm64,fadec}.a}
}
