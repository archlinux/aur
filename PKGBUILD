# Maintainer: Alexis Rossfelder <rossfelderalexis@gmail.com>
pkgname=discord-phoenix-bin
pkgver=0.1.0.2334
pkgrel=1
_build=gbd95647
pkgdesc="Discord Phoenix, the unreleased native Rust rewrite of the Discord client (alpha, prebuilt AppImage)"
arch=('x86_64')
url="https://sunbird.tools/"
license=('LicenseRef-custom')
depends=('fuse3' 'alsa-lib' 'at-spi2-core' 'cairo' 'cups' 'dbus' 'expat' 'glib2' 'mesa'
         'nspr' 'nss' 'pango' 'libpulse' 'systemd-libs' 'libx11' 'libxcb' 'libxcomposite'
         'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon' 'libxkbcommon-x11' 'libxrandr')
optdepends=('discord-phoenix-sunbird-bin: Sunbird plugin runtime and access-gate loader')
provides=('discord-phoenix')
conflicts=('discord-phoenix')
options=('!strip' '!debug')
# Third-party mirror of Discord's unreleased alpha builds, the same one sunbird.tools
# links to; it is not run by Discord or by this package. The checksum is the one
# sunbird.tools lists for this build.
source=("discord-phoenix-${pkgver}.AppImage::https://dl.redeem.saarland/desktop/${_build}/linux-x64.AppImage"
        "discord-phoenix.desktop")
noextract=("discord-phoenix-${pkgver}.AppImage")
sha256sums=('8c4cb5773e34e8d5c5116d8e821ccc51e6c1978636704f2143600636142b059c'
            '5e6b531ac59351975b0bfa7780897bc44ba73d857ccffb19fa90db0e27439fe2')

prepare() {
	# Only the AppImage runtime runs here, to pull the icon out of the image.
	chmod +x "$srcdir/discord-phoenix-${pkgver}.AppImage"
	cd "$srcdir"
	./discord-phoenix-${pkgver}.AppImage --appimage-extract 'com.discord.libdiscord.png' >/dev/null
}

package() {
	install -Dm755 "$srcdir/discord-phoenix-${pkgver}.AppImage" "$pkgdir/opt/discord-phoenix/discord-phoenix.AppImage"
	install -d "$pkgdir/usr/bin"
	ln -s /opt/discord-phoenix/discord-phoenix.AppImage "$pkgdir/usr/bin/discord-phoenix"
	install -Dm644 "$srcdir/discord-phoenix.desktop" "$pkgdir/usr/share/applications/discord-phoenix.desktop"
	install -Dm644 "$srcdir/squashfs-root/com.discord.libdiscord.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/com.discord.libdiscord.png"
}
