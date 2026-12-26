# Maintainer: juanvel400 <me@juanvel400.com>
pkgname=bsddialog
pkgver=1.2
pkgrel=1
pkgdesc="A utility and a library to build scripts and tools with TUI dialogs and widgets."
arch=('x86_64')
url="https://gitlab.com/alfix/bsddialog"
license=('BSD-2-Clause')
depends=('ncurses')
source=("$url/-/archive/$pkgver/bsddialog-$pkgver.tar.gz")
sha256sums=('09beefe5a74c63a975e0e5d53f6f4a0d65b6be832bdfb81862a1c3f423a68eda')

build() {
    cd "$pkgname-$pkgver"
    export CFLAGS+=" -Wno-error=unused-result"
    make
}

package() {
    cd "$pkgname-$pkgver"
    make DESTDIR="$pkgdir/" PREFIX=/usr install
}
