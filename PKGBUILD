# Maintainer: Andy Locks <jandylokc@gmail.com>
pkgname=tasse
pkgver=0.0.1
pkgrel=1
arch=('x86_64')
pkgdesc='A template creator utility for UNIX-like systems. Allows to conveniently create projects using templates.'
url="https://github.com/AndyLocks/tasse"
license=('GPL-3.0-or-later')
source=("$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('0583f5acb15306a60b461556d2e25c3e67cef51f06b50d453ebd9f3b7b4ec9d6')
depends=('glibc')
makedepends=('cmake')
options=(!buildflags)

build() {
    cd "$srcdir/$pkgname-$pkgver"

    cmake -B build -S "$srcdir/$pkgname-$pkgver"
    cmake --preset release
    cmake --build --preset release
}

package() {
    cd "$srcdir/$pkgname-$pkgver"

    install -Dm755 "build/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
