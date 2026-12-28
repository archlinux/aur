pkgname=mrxvt
pkgver=0.5.4
pkgrel=1
pkgdesc='Lightweight multi-tabbed X terminal emulator based on rxvt'
arch=('x86_64')
url='https://sourceforge.net/projects/materm/'
license=('GPL-2.0-or-later')
depends=('fontconfig' 'freetype2' 'glibc' 'libice' 'libjpeg-turbo' 'libpng'
         'libsm' 'libutempter' 'libx11' 'libxft' 'libxpm' 'libxrender' 'zlib')
backup=('etc/mrxvt/mrxvtrc'
        'etc/mrxvt/default.menu'
        'etc/mrxvt/submenus.menu')
source=("https://downloads.sourceforge.net/project/materm/mrxvt%20source/$pkgver/$pkgname-$pkgver.tar.gz"
        'fix-libpng-1.6.patch'
        'fix-multiple-definition-gcc10.patch')
sha256sums=('f403ad5a908fcd38a55ed0a7e1b85584cb77be8781199653a39b8af1a9ad10d7'
            '44b006fedac6d7f31fa3527e132a88688f14ee369a37f953d1590d829d4fcc6b'
            'ac5c73b4b24755036bee38448f810903093b6f4097a1178ebd696af7b6fa7dee')

prepare() {
  cd "$pkgname-$pkgver"
  patch -Np1 -i "$srcdir/fix-libpng-1.6.patch"
  patch -Np1 -i "$srcdir/fix-multiple-definition-gcc10.patch"
  # keep make from trying to regenerate the autotools files
  touch aclocal.m4 config.h.in
  touch configure Makefile.in */Makefile.in
}

build() {
  cd "$pkgname-$pkgver"
  # The code uses empty-parentheses function pointers, which C23
  # (the default since GCC 15) rejects.
  CFLAGS+=' -std=gnu17'
  ./configure \
    --prefix=/usr \
    --sysconfdir=/etc \
    --mandir=/usr/share/man \
    --enable-everything \
    --enable-xft \
    --enable-utempter \
    --disable-debug
  make
}

package() {
  cd "$pkgname-$pkgver"
  make DESTDIR="$pkgdir" install
}
