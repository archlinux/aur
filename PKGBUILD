# Maintainer: Stefan Husmann <stefan-husmann@t-online.de>

pkgname=hp2xx
pkgver=3.4.4
pkgrel=7
pkgdesc="Convert vector-oriented graphics data from HP-GL plotter language into a variety of popular graphics formats."
arch=('i686' 'x86_64')
depends=('libpng' 'libtiff' 'libjpeg-turbo' 'libx11')
url="http://www.gnu.org/software/$pkgname/"
license=('GPL')
_patches=(debian-01_manpage.diff
          debian-02_makefile.diff
          debian-03_segfault.diff
          debian-05_hpgl.c.diff
          debian-06_afl.diff
          debian-07_libpng.diff
          debian-08_typo.diff
          debian-09_fputs.diff
          svg-y-coordinates.patch)
source=("https://ftp.gnu.org/gnu/$pkgname/$pkgname-$pkgver.tar.gz" "${_patches[@]}")
md5sums=('18808580d24b7caf2c4c7045c093329f'
         'bea45e6be7efc2c82f15403f5fa93aef'
         'b0be6722ac778fb7c02ec8e2be3bdc70'
         '40bd9e15b08db3257eeedd85d9563359'
         '95f8d39125522afd430cc68963fd3dd8'
         'f24fb1865734ea006a861be22647e377'
         '557bd9fac44d865c8ddd839aa58a9b00'
         '38fac0089e6cea01a1c169d2ad2a06ad'
         '1d2e443891f34ac6ecbdfdae270ef991'
         '4a5c03e125fbf115cb34fc38c73e3294')

prepare() {
  cd "$pkgname-$pkgver"
  local patchfile
  for patchfile in "${_patches[@]}"; do
    patch --batch --forward --fuzz=0 -p1 < "$srcdir/$patchfile"
  done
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
