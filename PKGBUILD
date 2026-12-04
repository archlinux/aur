# Maintainer: Piero <biagini93@ik.me>
pkgname=nirilayout-bin
_pkgname=nirilayout
pkgver=0.5.1
pkgrel=1
pkgdesc="Quickly switch niri output configuration between different layouts (GTK switcher, prebuilt binary)"
arch=('x86_64')
url="https://github.com/Piero-93/nirilayout"
license=('MIT')
depends=('gtk4' 'gtk4-layer-shell' 'glib2' 'cairo' 'pango' 'gdk-pixbuf2' 'graphene' 'glibc')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("$_pkgname-$pkgver::$url/releases/download/v$pkgver/$_pkgname"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/Piero-93/nirilayout/v$pkgver/LICENSE"
        "README-$pkgver.md::https://raw.githubusercontent.com/Piero-93/nirilayout/v$pkgver/README.md")
sha256sums=('c86be205b1016fda83f377da70aad33b6eae24823c2858652d032637c687567b'
            '25f0a4e4c698ba4069be66bfda51c61ae2067ee7882d542b2f254ea3e7dce39e'
            '4d941bfc9d92d05fdd5215975a0d9bb2d699a1a26853619d110f34dec86863eb')

package() {
	install -Dm755 "$_pkgname-$pkgver" "$pkgdir/usr/bin/$_pkgname"
	install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 "README-$pkgver.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
