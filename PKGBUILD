# Maintainer: Alexis Rossfelder <rossfelderalexis@gmail.com>
pkgname=hermes-webui-desktop-bin
pkgver=0.7.0
pkgrel=2
pkgdesc="Desktop shell for the Hermes Agent web interface"
arch=('x86_64')
url="https://github.com/hermes-webui/hermes-desktop-rust"
license=('MIT')
depends=('cairo' 'dbus' 'gcc-libs' 'gdk-pixbuf2' 'glib2' 'gtk3' 'libsoup3' 'webkit2gtk-4.1')
provides=('hermes-webui-desktop')
conflicts=('hermes-webui-desktop')
options=('!strip')
_gh="https://github.com/hermes-webui/hermes-desktop-rust"
_deb="Hermes.WebUI.Desktop_${pkgver}_lin_x86_64.deb"
source=("$pkgname-$pkgver.deb::$_gh/releases/download/v$pkgver/$_deb"
        "$pkgname-LICENSE-$pkgver::$_gh/raw/v$pkgver/LICENSE")
sha256sums=('e939304701c689a88a241c805077f69ca9bea819d0def7a3af893c0359002a7d'
            'b01da3186f839cface22b6ad96d63c93a20d04d7f38188cf0fd027ca806f2477')
noextract=("$pkgname-$pkgver.deb")

package() {
	bsdtar -xf "$srcdir/$pkgname-$pkgver.deb" -C "$srcdir" data.tar.gz
	bsdtar -xf "$srcdir/data.tar.gz" -C "$pkgdir"

	find "$pkgdir/usr" -type d -exec chmod 755 {} \;
	find "$pkgdir/usr" -type f -exec chmod 644 {} \;
	chmod 755 "$pkgdir/usr/bin/hermes-webui-desktop"

	mv "$pkgdir/usr/share/applications/Hermes WebUI Desktop.desktop" \
		"$pkgdir/usr/share/applications/hermes-webui-desktop.desktop"

	install -Dm644 "$srcdir/$pkgname-LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
