# Maintainer: Marko Zivic <marko.b.zivic@gmail.com>
pkgname=donacord-lite
pkgver=1.6.1
pkgrel=1
pkgdesc="The most feature rich Discord/Fluxer/Spacebar TUI client. Lite version without media and call support."
arch=('x86_64')
url="https://github.com/sparklost/donacord"
license=('LicenseRef-SparkLost')
provides=('donacord')
conflicts=('donacord')
depends=()
makedepends=()
optdepends=('xclip: clipboard support on X11'
            'wl-clipboard: clipboard support on Wayland'
            'aspell: spellchecking'
            'yt-dlp: youtube support'
            'mpv: youtube in native player'
            'imagemagick: make notification images round')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/$pkgver/$pkgname-$pkgver-linux.tar.gz")
sha256sums=('SKIP')
options=(!strip)

package() {
	install -Dm755 ./$pkgname "$pkgdir/usr/bin/donacord"
	install -dm755 "$pkgdir/usr/share/doc/$pkgname"
	install -Dm644 ./docs/*.md "$pkgdir/usr/share/doc/$pkgname/"
	install -Dm644 ./README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
	install -Dm644 ./LICENSE "$pkgdir/usr/share/licenses/donacord/LICENSE"
	install -Dm644 ./com.sparklost.donacord.desktop "$pkgdir/usr/share/applications/com.sparklost.donacord.desktop"
	# patch the desktop file so Exec points to the correct installed binary path
    sed -i 's/^Exec=.*/Exec=donacord/' "$pkgdir/usr/share/applications/com.sparklost.donacord.desktop"
    install -Dm644 ./donacord.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.sparklost.donacord.svg"
}
