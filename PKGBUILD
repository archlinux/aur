# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Felix Golatofski <contact@xdfr.de>
# Contributor: Marcos Heredia <chelqo at gmail dot com>
# Contributor: Juan Diego Tascon

pkgname=tzclock
pkgver=4.9
pkgrel=1
pkgdesc="Cairo clock to display the time around the world"
arch=(x86_64 armv7h aarch64)
url="https://theknight.co.uk"
license=(GPL-3.0-only)
depends=(gtk3 libnotify libdial)
changelog=CHANGELOG
source=("$pkgname-$pkgver.tar.bz2::$url/releases/Source/$pkgname-$pkgver.tar.bz2")
sha256sums=('d922a8a47dfb7a5d9c3ce7fb4d4449cab3702d6b33dc684aa2181f884abdefc0')

build() {
    cd "$pkgname-$pkgver"
    ./configure --prefix=/usr
    make
}

package() {
    cd "$pkgname-$pkgver"
    DESTDIR="$pkgdir/" make install
    install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 AUTHORS tzclock.spec -t "$pkgdir/usr/share/doc/$pkgname/"
}
