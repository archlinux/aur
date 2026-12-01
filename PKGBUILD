# Maintainer: Alexis Rossfelder <rossfelderalexis@gmail.com>
pkgname=discord-phoenix-sunbird-bin
epoch=1
pkgver=0.1.0.2334
pkgrel=2
_build=gbd95647
_loader=2026.11.30.1711-a501a6b
pkgdesc="Discord Phoenix (unreleased native Rust client, alpha) with the Sunbird plugin runtime preloaded"
arch=('x86_64')
url="https://sunbird.tools/"
license=('LicenseRef-custom' 'EUPL-1.2')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'cups' 'dbus' 'expat' 'glib2' 'mesa'
         'nspr' 'nss' 'pango' 'libpulse' 'systemd-libs' 'libx11' 'libxcb' 'libxcomposite'
         'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon' 'libxkbcommon-x11' 'libxrandr')
provides=('discord-phoenix')
conflicts=('discord-phoenix' 'discord-phoenix-bin')
options=('!strip' '!debug')
# The AppImage comes from the third-party mirror sunbird.tools links to (not run by
# Discord or by this package); its checksum is the one sunbird.tools lists.
# The loader is Sunbird's (EUPL-1.2) prebuilt LD_PRELOAD runtime from assets.sunbird.tools.
# Nothing is patched on disk: the launcher preloads the loader, as Sunbird's own does.
# The loader URL is unversioned, so its checksum changes when Sunbird ships an update.
source=("discord-phoenix-${pkgver}.AppImage::https://dl.redeem.saarland/desktop/${_build}/linux-x64.AppImage"
        "libphoenix-${_loader}.so::https://assets.sunbird.tools/plugins/libphoenix-linux-x86_64.so"
        "discord-phoenix.desktop"
        "discord-phoenix.sh")
noextract=("discord-phoenix-${pkgver}.AppImage")
sha256sums=('8c4cb5773e34e8d5c5116d8e821ccc51e6c1978636704f2143600636142b059c'
            'aa447c87256fb289210ba90ea1c088aedda08de23e3f2191fc4194df74d60c54'
            '3cdbfd3335030f85ae0f10ba5ce72cfd687d294bc80eaf0c42fcb70f5e6657c0'
            'c582ff7ec775c6d398ec2b4e4101a62ded6557b522382054d5116f8b10486a75')

prepare() {
	# Only the AppImage runtime runs here, to unpack the image. It is installed
	# unpacked on purpose: run as an AppImage, Discord Phoenix writes its own
	# desktop entry and icons into ~/.local/share, which duplicates this package's
	# launcher (and bypasses the Sunbird wrapper).
	chmod +x "$srcdir/discord-phoenix-${pkgver}.AppImage"
	cd "$srcdir"
	./discord-phoenix-${pkgver}.AppImage --appimage-extract >/dev/null
}

package() {
	install -d "$pkgdir/opt/discord-phoenix" "$pkgdir/usr/share"
	cp -a "$srcdir/squashfs-root/usr" "$pkgdir/opt/discord-phoenix/usr"
	# Hicolor icons and docs belong in /usr/share; the image's own desktop entry is replaced by ours.
	mv "$pkgdir/opt/discord-phoenix/usr/share/icons" "$pkgdir/usr/share/icons"
	mv "$pkgdir/opt/discord-phoenix/usr/share/doc" "$pkgdir/usr/share/doc"
	rm -rf "$pkgdir/opt/discord-phoenix/usr/share"
	install -Dm755 "$srcdir/libphoenix-${_loader}.so" "$pkgdir/usr/lib/discord-phoenix/libphoenix.so"
	install -Dm755 "$srcdir/discord-phoenix.sh" "$pkgdir/usr/bin/discord-phoenix"
	install -Dm644 "$srcdir/discord-phoenix.desktop" "$pkgdir/usr/share/applications/discord-phoenix.desktop"
}
