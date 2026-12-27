# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Steven Allen <steven@stebalien.com>
# Contributor: Jakob Matthes <jakob.matthes@gmail.com>
# Contributor: G_Syme <demichan(at)mail(dot)upb(dot)de>

pkgname=roll
pkgver=2.8.0
pkgrel=1
arch=(i686 x86_64)
pkgdesc="A tool to roll a user-defined dice sequence and display the result"
url="https://github.com/matteocorti/roll"
depends=(glibc)
license=(GPL-2.0-or-later)
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/roll-$pkgver.tar.gz")
sha256sums=('4ef5463b4e2b39fb1027a1d7f6d3ee5fae863c84d1657e79cc548a03b760a110')

build() {
    cd "$pkgname-$pkgver"
    ./configure --prefix=/usr
    make
}

package() {
    cd "$pkgname-$pkgver"
    make DESTDIR="$pkgdir" install
}
