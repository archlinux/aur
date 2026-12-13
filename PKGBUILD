# Maintainer: Michał Wojdyła < micwoj9292 at gmail dot com >

pkgname=xorg-xfs
_commit=e431df1cefc2e5403ddaf839525987d7de157a1c
pkgver=1.2.2.r7.ge431df1
pkgrel=1
pkgdesc="X Font Server"
arch=('x86_64' 'i686')
url="https://xorg.freedesktop.org/"
license=('custom')
depends=('libxfont2')
makedepends=('git' 'xorg-font-util' 'xorgproto' 'xtrans')
groups=('xorg-apps' 'xorg')
#source=(https://xorg.freedesktop.org/archive/individual/app/xfs-${pkgver}.tar.gz)
#source=(git+https://gitlab.freedesktop.org/xorg/app/xfs.git#tag=xfs-$pkgver?signed)
source=(git+https://gitlab.freedesktop.org/xorg/app/xfs.git#commit=$_commit)
validpgpkeys=('2F7DBCAD5B30E668BBD516C1CFDF148828C642A7') # alanc
sha256sums=('962ca366c3b1aef9b69f017621d96f0c809520a8d737fddc583bc0a3811ed5fa')

pkgver() {
  cd xfs
  git describe | sed "s/^xfs-//; s/-/.r/; s/-/./"
}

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

