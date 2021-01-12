# Maintainer: Lennard Hofmann <lennard dot hofmann at web dot de>
pkgname=fish-fishtape
_reponame=fishtape
pkgver=4.1.0
pkgrel=1
pkgdesc='TAP-based test runner for the fish shell'
arch=(any)
url="https://github.com/jorgebucaran/$_reponame"
license=(MIT)
depends=('fish>=3.0')
source=("$pkgname-$pkgver.tar.gz::$url/archive/$pkgver.tar.gz")
sha256sums=('edc3c2d130c7b7544d98b2c2d0dfee407c812938d8791631a2b5bd635d3927ed')

package() {
	cd "$_reponame-$pkgver"
	install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE.md
	install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md
	install -Dm644 -t "$pkgdir/etc/fish/functions" functions/fishtape.fish
}
