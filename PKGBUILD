# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname=lizard
pkgver=2.2
pkgrel=1
pkgdesc="An efficient compressor with very fast decompression"
arch=('i686' 'x86_64')
url="https://github.com/inikep/lizard"
license=('BSD-2-Clause' 'GPL-2.0-or-later')
depends=('glibc')
provides=('liblizard.so')
options=('staticlibs')
source=("$pkgname-$pkgver-src.tar.gz::https://github.com/inikep/$pkgname/archive/v$pkgver.tar.gz")
sha256sums=('5415fe5d5e54e7075ba482f65e6a227375c4d2c50e5323efc904e447fc85310c')


build() {
  cd "$pkgname-$pkgver"

  make
}

check() {
  cd "$pkgname-$pkgver"

  #make test
}

package() {
  cd "$pkgname-$pkgver"

  make DESTDIR="$pkgdir" PREFIX="/usr" install
  install -Dm644 "lib/LICENSE" "$pkgdir/usr/share/licenses/lizard/LICENSE"
}
