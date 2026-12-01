# Maintainer: Alexis Rossfelder <rossfelderalexis@gmail.com>
pkgname=discord-phoenix-bin
pkgver=0.1.0.2334
pkgrel=3
_build=gbd95647
pkgdesc="Native Rust Discord client, alpha AppImage (needs Discord alpha channel access)"
arch=('x86_64')
url="https://sunbird.tools/"
license=('LicenseRef-custom')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'gcc-libs' 'glib2' 'libcups' 'libpulse'
         'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
         'libxkbcommon-x11' 'libxrandr' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs')
optdepends=('discord-phoenix-sunbird-bin: Sunbird plugin runtime and access-gate loader')
provides=('discord-phoenix')
conflicts=('discord-phoenix')
options=('!strip' '!debug')
install=$pkgname.install
# Third-party mirror of Discord's unreleased alpha builds, the same one sunbird.tools
# links to; it is not run by Discord or by this package. The checksum is the one
# sunbird.tools lists for this build. Discord publishes no official download for it.
_mirror="https://dl.redeem.saarland/desktop/${_build}"
source=("discord-phoenix-${pkgver}.AppImage::$_mirror/linux-x64.AppImage"
        "discord-phoenix.desktop")
noextract=("discord-phoenix-${pkgver}.AppImage")
sha256sums=('8c4cb5773e34e8d5c5116d8e821ccc51e6c1978636704f2143600636142b059c'
            '5e6b531ac59351975b0bfa7780897bc44ba73d857ccffb19fa90db0e27439fe2')

prepare() {
	# Only the AppImage runtime runs here, to unpack the image. It is installed unpacked
	# on purpose: run as an AppImage, Discord Phoenix writes its own desktop entry and
	# icons into ~/.local/share, which duplicates this package's launcher (and bypasses
	# the Sunbird wrapper).
	chmod +x "$srcdir/discord-phoenix-${pkgver}.AppImage"
	cd "$srcdir"
	./discord-phoenix-${pkgver}.AppImage --appimage-extract >/dev/null
}

package() {
	install -d "$pkgdir/opt/discord-phoenix" "$pkgdir/usr/share"
	cp -a "$srcdir/squashfs-root/usr" "$pkgdir/opt/discord-phoenix/usr"
	# Hicolor icons and docs belong in /usr/share; the image's own desktop entry is
	# replaced by ours.
	mv "$pkgdir/opt/discord-phoenix/usr/share/icons" "$pkgdir/usr/share/icons"
	mv "$pkgdir/opt/discord-phoenix/usr/share/doc" "$pkgdir/usr/share/doc"
	rm -rf "$pkgdir/opt/discord-phoenix/usr/share"
	install -Dm644 "$pkgdir/usr/share/doc/discord-phoenix/ThirdPartyNotices.html" \
		"$pkgdir/usr/share/licenses/$pkgname/ThirdPartyNotices.html"
	install -d "$pkgdir/usr/bin"
	ln -s /opt/discord-phoenix/usr/bin/discord-phoenix "$pkgdir/usr/bin/discord-phoenix"
	install -Dm644 "$srcdir/discord-phoenix.desktop" \
		"$pkgdir/usr/share/applications/discord-phoenix.desktop"
}
