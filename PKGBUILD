# Maintainer: Peter blackman <peter at pblackman dot plus dot com>
# 16-Dec-2026
#

pkgname=cevomapgen
pkgver=46
pkgrel=1
pkgdesc="External Random Map Generator for C-evo"
arch=('x86_64' 'aarch64')
url="https://sourceforge.net/projects/$pkgname"
license=('GPL-3.0-or-later')
depends=('qt6pas' 'glibc' 'libx11' 'hicolor-icon-theme')
makedepends=('fpc' 'lazarus-qt6')
source=(https://sourceforge.net/projects/$pkgname/files/Source/$pkgname-$pkgver.tar.xz)
# source=("$pkgname-$pkgver".tar.xz)
sha256sums=('84838d9cf7d59964de5bd1fbfd412652d7ef399951d82ae28a2ebe7a5e0a54fd')

build() {
  cd "$srcdir/$pkgname-$pkgver"
  make -B LAZDIR=--lazarusdir=/usr/lib/lazarus all
}

package() {
  cd "$pkgname-$pkgver"
  make DESTDIR="$pkgdir/" prefix=/usr install
  
# Copy ref doc to where the GUI looks for it  
  mkdir "$pkgdir/"usr/share/doc/c-evo-map-gen
  cp -v "$pkgdir/"usr/share/doc/cevomapgen/Reference.html "$pkgdir/"usr/share/doc/c-evo-map-gen/Reference.html
}
