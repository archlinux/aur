# Maintainer: Michał Wojdyła < micwoj9292 at gmail dot com >

pkgname=xorg-xfs
pkgver=1.2.2
pkgrel=2
pkgdesc="X Font Server"
arch=('x86_64' 'i686')
url="https://xorg.freedesktop.org/"
license=('custom')
depends=('libxfont2')
makedepends=('git' 'xorg-font-util' 'xorgproto' 'xtrans')
groups=('xorg-apps' 'xorg')
#source=(https://xorg.freedesktop.org/archive/individual/app/xfs-${pkgver}.tar.gz)
source=(git+https://gitlab.freedesktop.org/xorg/app/xfs.git#tag=xfs-$pkgver)
sha256sums=('2cf103d1927e9ffd2a96a9a3107466737041f47d3194d7c1d5a65d66e27b517c')

prepare() {
  cd xfs
  autoreconf -fi
}

build() {
  cd xfs
  CFLAGS+=" -Wno-error=array-bounds"
  ./configure --prefix=/usr --sysconfdir=/etc
  make
}

package() {
  cd xfs
  make DESTDIR="${pkgdir}" install
  install -Dm644 COPYING "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
}

