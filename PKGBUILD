# Maintainer: Furkan Bekçi (salvoton) <furo@tuta.io>
pkgname=parus
pkgver=1.2.0
pkgrel=1
pkgdesc="A package search TUI for Paru, powered by Skim"
arch=("any")
url="https://github.com/salvoton/parus"
license=("GPL-3.0-only")
depends=("paru" "skim" "bash")
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('067f790ba166a0d3032ac08ff15ef6685959f64a1092506b3b40f1b8191d786f')

package() {
	install -Dm755 "$srcdir/$pkgname-$pkgver/parus" "$pkgdir/usr/bin/parus"
}
