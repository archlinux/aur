# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Brian Bidulock <bidulock@openss7.org>
# Contributor: Jim Rees at rees.org

pkgname=xfishtank
pkgver=3.3.2
pkgrel=1
pkgdesc="Fish swimming across your Root Window"
arch=('i686' 'x86_64')
url="https://ratrabbit.nl/ratrabbit/software/${pkgname}/index.html"
license=('MIT')
depends=('libx11' 'libxext' 'libxcb' 'libxau' 'libxdmcp' 'imlib2' 'libpng' 'glib2' 'libxpm' 'cairo' 'gtk3' 'libxtst' 'gdk-pixbuf2' 'libxkbcommon' 'libxinerama')
makedepends=('imake')

source=("https://ratrabbit.nl/downloads/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('e0f07415676d68f14e3a931ee42b046c46d5648cf55db65eb37cc21aaa90f96c')

build() {
  cd "$srcdir/$pkgname-$pkgver"
  ./configure --prefix=/usr
  make
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  make DESTDIR=${pkgdir} install

  mkdir -p ${pkgdir}/usr/share/licenses/"$pkgname"
  install -m 644 COPYING ${pkgdir}/usr/share/licenses/"$pkgname"/LICENSE
}

