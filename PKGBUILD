# Maintainer: Nex Stuhlmüller <n at ncxy dot de>

_name=allo
pkgbase=${_name}
pkgname=(otf-${_name} woff2-${_name} ttf-${_name})
pkgver=1.2.4
pkgrel=1
pkgdesc='A friendly, free, and open source font family'
arch=(any)
url="https://github.com/joshpuckett/${_name}"
license=(OFL-1.1)
_archive=Allo-$pkgver
source=("$url/releases/download/v$pkgver/$_archive.zip")
sha256sums=('8ad61ce18b8b95eafc9f4ed1d062d53f8705600d7cece0fe5fee52907eeb9ad3')

package_otf-allo() {
	cd "$_archive"
	provides=("$pkgbase=$pkgver" $pkgname-font)
	replaces=($pkgname-text)
	install -Dm0644 -t "$pkgdir/usr/share/fonts/Allo/OTF/" "fonts/otf/"*.otf
	install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" OFL.txt
}

package_woff2-allo() {
	cd "$_archive"
	provides=("$pkgbase=$pkgver" $pkgname-text)
	install -Dm0644 -t "$pkgdir/usr/share/fonts/Allo/WOFF2/" "fonts/webfonts/"*.woff2
	install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" OFL.txt
}

package_ttf-allo() {
	cd "$_archive"
	provides=("$pkgbase=$pkgver" $pkgname-text)
	install -Dm0644 -t "$pkgdir/usr/share/fonts/Allo/WOFF2/" "fonts/variable/"*.ttf
	install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" OFL.txt
}
