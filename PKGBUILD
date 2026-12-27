# Maintainer: Philippe Widmer <pw@earthwave.ch>

pkgname=anycpc
pkgver=1.0.4
pkgrel=1
pkgdesc='Amstrad CPC emulator'
arch=('x86_64')
url='https://github.com/freanux/anycpc'
license=('GPL-3.0-or-later')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libstdc++'
         'openal>=1.21.0' 'qt6-base' 'qt6-svg' 'sdl2-compat' 'zlib')

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('778ab627bc3dbc24dcf738034d1e9114fadf8fefe00f1b065a74577cdb0f241c')

build() {
    mkdir -p "$srcdir/build"
    cd "$srcdir/build"
    qmake6 "$srcdir/$pkgname-$pkgver/AnyCPC.pro" CONFIG+=release CONFIG+=silent PREFIX=/usr \
        'RCC_CXX=$$QMAKE_CXX $(CXXFLAGS) -fno-lto'
    make
}

package() {
    cd "$srcdir/build"
    make INSTALL_ROOT="$pkgdir" install
}
