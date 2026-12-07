# Maintainer: Caleb Maclennan <caleb@alerque.com>

_name=johan-1595
pkgbase=$_name-font
pkgname=(ttf-$_name ttf-$_name-variable ttf-$_name-decorative)
pkgver=1.0.2
pkgrel=1
pkgdesc='A blackletter display family with variable width and weight, historical character, and a ornamental companions'
arch=(any)
url="https://mrfrisby.com/$_name"
license=(custom)
_archive="${_name/-/}-$pkgver"
_archive="${_archive^}"
source=("$url/$_archive.zip")
sha256sums=('26cd2298477a0d7319da5bdad44b601c9ed5096bc61929c10788e03b99cbdf42')

package_ttf-johan-1595() {
	provides=("$pkgbase")
	cd "$_archive"
	install -Dm0644 -t "$pkgdir/usr/share/fonts/TTF/" fonts/text/static/*.ttf
	install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE.txt
}

package_ttf-johan-1595-variable() {
	provides=("$pkgbase-variable")
	cd "$_archive"
	install -Dm0644 -t "$pkgdir/usr/share/fonts/OTF/" fonts/text/*.ttf
	install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE.txt
}

package_ttf-johan-1595-decorative() {
	provides=("$pkgbase-variable")
	cd "$_archive"
	install -Dm0644 -t "$pkgdir/usr/share/fonts/TTF/" fonts/decorative/*.ttf
	install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE.txt
}
