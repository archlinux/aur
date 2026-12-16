# Maintainer: Peter blackman <peter at pblackman dot plus dot com>
# 16-Dec-2026
#

pkgname=cevomapgen
pkgver=45
pkgrel=1
pkgdesc="External Random Map Generator for C-evo"
arch=('x86_64' 'aarch64')
url="https://sourceforge.net/projects/$pkgname"
license=('GPL-3.0-or-later')
depends=('qt6pas' 'glibc' 'libx11' 'hicolor-icon-theme')
makedepends=('fpc' 'lazarus-qt6')
source=(https://sourceforge.net/projects/$pkgname/files/Source/$pkgname-$pkgver.tar.xz)
# source=("$pkgname-$pkgver".tar.xz)
sha256sums=('1dd5e9c4344fd4180e1122326d9758d225e4aafa58a384c0883f2716f4fbbdee')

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
