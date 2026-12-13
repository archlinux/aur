# Maintainer: Michał Wojdyła < micwoj9292 at gmail dot com >

pkgname=xorg-xfs
pkgver=1.2.2
pkgrel=1
pkgdesc="X Font Server"
arch=('x86_64' 'i686')
url="https://xorg.freedesktop.org/"
license=('custom')
depends=('libxfont2')
makedepends=('xorgproto' 'xtrans')
groups=('xorg-apps' 'xorg')
source=(https://xorg.freedesktop.org/archive/individual/app/xfs-${pkgver}.tar.gz)
sha256sums=('6ff32c2c56469c30e095549cdf53fc719c173d571e400c5c368012023be3aafe')

build() {
  cd xfs-${pkgver}
  CFLAGS+=" -Wno-error=array-bounds"
  ./configure --prefix=/usr --sysconfdir=/etc
  make
}

package() {
  cd xfs-${pkgver}
  make DESTDIR="${pkgdir}" install
  install -Dm644 COPYING "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
}

