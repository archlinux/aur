# Contributor: Scott Little <swlittle7 [at] gmail.com>
# Maintainer: tee < teeaur at duck dot com >
pkgname=uniclip
pkgver=2.3.6
pkgrel=1
pkgdesc="Universal Clipboard, ala Apple"
arch=(x86_64)
url="https://github.com/quackduck/uniclip"
license=(MIT)
depends=(glibc)
makedepends=(go)
source=("$url/archive/v$pkgver.tar.gz")
b2sums=('f4a4a07b29898b3bc332200487b60cb2d70bce3479e8763d4600afa3526dae0ecec63c06998e4b17408832a0b6e7045dfbf41de690151bcd6f6331f1d8aad33f')

build() {
	cd "$pkgname-$pkgver"
	go build -trimpath
}

package() {
	cd "$pkgname-$pkgver"
	install -Dm755 uniclip -t "$pkgdir/usr/bin/"
	install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
	install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
