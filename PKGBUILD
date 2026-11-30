# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Christoph J. Thompson <thompsonc at protonmail dot ch>

_name=freeblocks
pkgname="${_name}-git"
epoch=1
pkgver=0.5.r64.gec356b4
pkgrel=1
pkgdesc="Tetris Attack-like puzzle game"
arch=('i686' 'x86_64')
url="https://github.com/dorkster/${_name}"
license=('GPL-3.0-or-later')
conflicts=('freeblocks')
provides=('freeblocks')
replaces=('freeblocks')
depends=('sdl2' 'sdl2_image' 'sdl2_mixer' 'sdl2_ttf' 'hicolor-icon-theme')
makedepends=('git' 'cmake')

source=("$pkgname::git+$url")
sha256sums=('SKIP')

pkgver() {
  cd "${pkgname}"

  git describe --long --tags | \
    sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "${pkgname}"

  cmake \
    -DCMAKE_C_FLAGS="${CFLAGS}" \
    -DCMAKE_INSTALL_PREFIX=/usr .
  make
}

package() {
  cd "${pkgname}"
  make DESTDIR="${pkgdir}" install
}

