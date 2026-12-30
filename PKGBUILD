# Maintainer: Philippe Widmer <pw@earthwave.ch>

pkgname=anycpc
pkgver=1.1.0
pkgrel=1
pkgdesc='Amstrad CPC emulator'
arch=('x86_64')
url='https://github.com/freanux/anycpc'
license=('GPL-3.0-or-later')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libstdc++'
         'openal>=1.21.0' 'qt6-base' 'qt6-svg' 'sdl2-compat' 'zlib')
options=('lto')

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('f33b19a2e12017c5136cf8972ae1136f98b1ffb9f110c1ca8da8d75f8a84a447')

build() {
    mkdir -p "$srcdir/build"
    cd "$srcdir/build"
    local -a release_flags=('QMAKE_CXXFLAGS_RELEASE+=-O3')
    # Keep the package portable by default. Enable CPU-specific code for local builds.
    if [[ ${ANYCPC_NATIVE_BUILD:-0} == 1 ]]; then
        release_flags+=('QMAKE_CXXFLAGS_RELEASE+=-march=native')
    fi
    qmake6 "$srcdir/$pkgname-$pkgver/AnyCPC.pro" CONFIG+=release CONFIG+=silent PREFIX=/usr "${release_flags[@]}" \
        'RCC_CXX=$$QMAKE_CXX $(CXXFLAGS) -fno-lto'
    make
}

package() {
    cd "$srcdir/build"
    make INSTALL_ROOT="$pkgdir" install
}
