# Maintainer: tee < teeaur at duck dot com >

pkgname=bookmarkfs
pkgver=0.1.9
pkgrel=1
pkgdesc='A FUSE-based pseudo-filesystem which provides an interface to the bookmark data of web browsers'
arch=(x86_64)
url='https://nongnu.org/bookmarkfs'
license=(GPL-3.0-or-later)
makedepends=(autoconf-archive)
depends=(fuse3 glibc jansson libseccomp readline sqlite)
source=("$pkgname-$pkgver.tgz::https://git.sr.ht/~cismonx/bookmarkfs/archive/v$pkgver.tar.gz")
#source=("$pkgname-$pkgver.tgz::https://codeberg.org/cismonx/bookmarkfs/archive/v$pkgver.tar.gz")
b2sums=('9fdda73eb879b89e79db64938c6caeae75c922ddf463913451aeb24927a7a281f62a220bb8e9ba001cacce9301dacc5b72f21958de565ad625e9c6b94facf3e0')

build() {
  cd "$pkgname"
  autoreconf -i
  ./configure \
    --enable-backend-chromium \
    --enable-backend-firefox \
    --enable-bookmarkfs-util \
    --enable-bookmarkfs-mount \
    --enable-bookmarkfs-fsck \
    --enable-bookmarkfs-mkfs \
    --enable-bookmarkctl \
    --prefix /usr
  make -j
}

package() {
  cd "$pkgname"
  make install DESTDIR="$pkgdir"
  make install-info DESTDIR="$pkgdir"
  install -Dm644 COPYING -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md INSTALL.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
