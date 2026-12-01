# Maintainer: Alexis Rossfelder <rossfelderalexis@gmail.com>
pkgname=pomme-launcher-bin
pkgver=0.1.2
pkgrel=2
pkgdesc="Launcher for PommeMC, a Minecraft client written in Rust from scratch"
arch=('x86_64')
url="https://github.com/PommeMC/Client"
license=('GPL-3.0-or-later')
depends=('cairo' 'dbus' 'gcc-libs' 'gdk-pixbuf2' 'glib2' 'gtk3' 'libsoup3' 'webkit2gtk-4.1')
provides=('pomme-launcher')
conflicts=('pomme-launcher')
options=('!strip')
_gh="https://github.com/PommeMC/Client"
source=("$pkgname-$pkgver.deb::$_gh/releases/download/launcher-v$pkgver/pomme-launcher-linux-x64-gnu.deb"
        "$pkgname-LICENSE-$pkgver::$_gh/raw/launcher-v$pkgver/LICENSE"
        "$pkgname-THIRD_PARTY_LICENSES-$pkgver.md::$_gh/raw/launcher-v$pkgver/THIRD_PARTY_LICENSES.md")
sha256sums=('955a1718ff143d06bbeb56e22ce7930c005a8ad23cc409061c06097dd9b02a30'
            'ae468e0990205edd38c9caa7309aa84bac7ea4b767988ee3766fc046a1eea4f3'
            '36757ae7fe1dda3c18b39269b38e8f078a204f7021fff63e95b303ba026215b8')
noextract=("$pkgname-$pkgver.deb")

package() {
	bsdtar -xf "$srcdir/$pkgname-$pkgver.deb" -C "$srcdir" data.tar.gz
	bsdtar -xf "$srcdir/data.tar.gz" -C "$pkgdir"

	find "$pkgdir/usr" -type d -exec chmod 755 {} \;
	find "$pkgdir/usr" -type f -exec chmod 644 {} \;
	chmod 755 "$pkgdir/usr/bin/pomme-launcher" "$pkgdir/usr/bin/generate-bindings"

	mv "$pkgdir/usr/share/applications/Pomme Launcher.desktop" \
		"$pkgdir/usr/share/applications/pomme-launcher.desktop"
	sed -i 's/^Categories=$/Categories=Game;/' "$pkgdir/usr/share/applications/pomme-launcher.desktop"

	install -Dm644 "$srcdir/$pkgname-LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 "$srcdir/$pkgname-THIRD_PARTY_LICENSES-$pkgver.md" \
		"$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES.md"
}
