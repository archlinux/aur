# Maintainer: kleintux <reg-archlinux AT klein DOT tuxli DOT ch>
# Contributor: Eric Bélanger <eric@archlinux.org>

pkgname=foobillard++
pkgver=3.42beta
pkgrel=8
pkgdesc="An OpenGL billiard game"
arch=('x86_64')
url="https://foobillardplus.sourceforge.net/"
# code: GPL-2.0-only, bundled music: CC BY-NC-ND 2.0 DE (see data/music/music.txt)
license=('GPL-2.0-only' 'LicenseRef-CC-BY-NC-ND-2.0-DE')
depends=('freetype2' 'libpng' 'glu' 'libgl' 'sdl12-compat' 'sdl_net' 'sdl_mixer')
replaces=('foobillard')
source=("https://downloads.sourceforge.net/foobillardplus/foobillardplus-${pkgver}.tar.gz")
sha256sums=('e276b70674a7d788c45eeff89f1f5db5d48d871a1ab92103813d424a3761e1d9')

prepare() {
  cd foobillardplus-${pkgver}
  sed -i 's|/opt/foobillardplus/bin/||' foobillardplus.desktop
  sed -i 's|/opt/foobillardplus/||' foobillardplus.desktop
  sed -e 's|freetype-config|pkg-config freetype2|g' -i src/Makefile.am
  sed -e 's|inline float|float|g' -i src/vmath.*
  # abs() on a float without <stdlib.h>: error with GCC >= 14, fabsf is what was meant
  sed -e 's|float abs_y = abs(y);|float abs_y = fabsf(y);|' -i src/vmath.c
}

build() {
  cd foobillardplus-${pkgver}
  autoreconf -fi
  # --enable-standard keeps our CFLAGS (otherwise configure wipes them)
  ./configure --prefix=/usr/share --enable-standard
  make
}

package() {
  cd foobillardplus-${pkgver}
  make DESTDIR="${pkgdir}" datadir="${pkgdir}/usr/share/foobillardplus/data" \
    prefix="$pkgdir"/usr/share install

  install -d "${pkgdir}"/usr/{bin,share/{applications,pixmaps}}
  mv "${pkgdir}"/usr/share/{AUTHORS,COPYING,ChangeLog,INSTALL,README,TODO} "${pkgdir}/usr/share/foobillardplus"
  mv "${pkgdir}"/usr/share/foobillardplus.desktop "${pkgdir}"/usr/share/applications
  mv "${pkgdir}"/usr/share/foobillardplus.{png,xbm} "${pkgdir}"/usr/share/pixmaps
  ln -s /usr/share/foobillardplus/bin/foobillardplus "${pkgdir}"/usr/bin/foobillardplus

  install -Dm644 data/music/music.txt "${pkgdir}/usr/share/licenses/${pkgname}/music.txt"
}
