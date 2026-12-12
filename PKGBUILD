# Maintainer: TwoFinger
# Contributor: Christian Neukirchen <chneukirchen@gmail.com>

pkgname=ded
pkgver=20261207
_td_pkgver=20261207
pkgrel=1
pkgdesc="directory editor, file manager similar to Emacs dired"
arch=(i686 x86_64)
url="https://invisible-island.net/ded/ded.html"
license=(custom:BSD)
depends=(ncurses)
# Just in case neither $EDITOR is set, nor vi/vim/vile/ed were installed.
# Can be uninstalled later.
makedepends=(ed)
source=(https://invisible-island.net/archives/ded/$pkgname-$pkgver.tgz
        https://invisible-island.net/archives/ded/td_lib-$_td_pkgver.tgz)
sha256sums=(
            79403f5359f3cf7b3ae44495258b5dba985067139d8bf704254bf04bf4e5ec67
            16df6910a1205c56ae5f8cbd2a940bf5bc8306d553627d2d5ff7f24fad419d0d
           )

build() {
  cd "$srcdir/td_lib-$_td_pkgver"
  ./configure --prefix=/usr
  make -j1

  cd "$srcdir/$pkgname-$pkgver"
  ./configure --prefix=/usr
  make -j1
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  make -j1 DESTDIR="$pkgdir/" install
  install -D -m644 COPYING "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

# vim:set ts=2 sw=2 et:
