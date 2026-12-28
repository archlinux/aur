# Maintainer: Philippe Widmer <pw@earthwave.ch>

pkgname=anycpc
pkgver=1.0.5
pkgrel=1
pkgdesc='Amstrad CPC emulator'
arch=('x86_64')
url='https://github.com/freanux/anycpc'
license=('GPL-3.0-or-later')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libstdc++'
         'openal>=1.21.0' 'qt6-base' 'qt6-svg' 'sdl2-compat' 'zlib')

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('f0bd0d8649bdb4dc962e6032da43443c6abb4c11e22ca089e3893768aa24aa60')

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
