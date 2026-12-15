# Maintainer: Stefan Husmann <stefan-husmann@t-online.de>

pkgname=hp2xx
pkgver=3.4.4
pkgrel=6
pkgdesc="Convert vector-oriented graphics data from HP-GL plotter language into a variety of popular graphics formats."
arch=('i686' 'x86_64')
depends=('libpng' 'libtiff' 'libjpeg-turbo' 'libx11')
url="http://www.gnu.org/software/$pkgname/"
license=('GPL')
source=("https://ftp.gnu.org/gnu/$pkgname/$pkgname-$pkgver.tar.gz" libpng.patch svg-y-coordinates.patch)
md5sums=('18808580d24b7caf2c4c7045c093329f'
         '22d577c7f10ada9370e06cf095af9ae9'
         '93bbcf8c7a15cb691c387c3a38e90d0d')

prepare() {
  cd $pkgname-$pkgver
  patch -p1 < $srcdir/libpng.patch
  patch -p1 < "$srcdir/svg-y-coordinates.patch"
  sed -i '95s+\@+ at +' doc/hp2xxinf.tex
}

build() {
  cd $pkgname-$pkgver
  make all
  cd doc
  makeinfo hp2xxinf.tex -o hp2xx.info
}

package () {
  cd $pkgname-$pkgver
  install -d "$pkgdir"/usr/share/{man/man1,info} "$pkgdir"/usr/bin
  make install prefix="$pkgdir"/usr \
       man1dir="$pkgdir"/usr/share/man/man1 \
       infodir="$pkgdir"/usr/share/info
}
