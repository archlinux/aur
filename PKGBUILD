# Contributor: George Rawlinson <grawlinson@archlinux.org>
# Contributor: Carl Smedstad <carsme@archlinux.org>
# Contributor: Sergej Pupykin <pupykin.s+arch@gmail.com>
# Contributor: Enrico Morelli <morelli@cerm.unifi.it>

pkgname=motif-thentenaar
pkgver=2.6.0
pkgrel=0
pkgdesc="A fork of Open Motif"
arch=('x86_64')
url="https://github.com/thentenaar/motif"
license=('LGPL-2.1-or-later')
depends=(
  fontconfig
  glibc
  libjpeg-turbo   # --with-jpeg (default)
  libpng          # --with-png (default)
  libx11
  libxext
  libxft
  libxmu
  libxp
  libxt
  libxcursor      # xcursor.pc, --with-libxcursor (default)
  libxinerama     # xinerama.pc, --with-libxinerama
  libxrandr       # xrandr.pc, --with-libxrandr (default)
  #libglvnd        # gl.pc, --enable-glw
)
makedepends=(
  xbitmaps
  xorgproto
)
provides=(motif=$pkgver openmotif=$pkgver)
conflicts=(motif openmotif)
source=("$pkgname::git+https://github.com/thentenaar/motif#tag=v$pkgver")
sha256sums=('fca68de55363853c0d45cc76616b5fba6329623e9317b050ca69fd8b887f522d')

prepare() {
  cd $pkgname
  autoreconf -fi
}

build() {
  cd $pkgname
  ./configure \
    --prefix=/usr   \
    --with-demos    \
    --with-xrandr   \
    --with-xcursor  \
    --with-xinerama \
    ;
  # cargo cult from arch's motif package:
  sed -i -e 's/ -shared / -Wl,-O1,--as-needed\0/g' libtool
  make
}

package() {
  cd $pkgname
  make DESTDIR="$pkgdir" install
}

# vim: ts=2:sw=2:et
