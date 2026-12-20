# Maintainer: Alexis Rossfelder <rossfelderalexis@gmail.com>
pkgname=discord-phoenix-bin
pkgver=2.0.100825
pkgrel=2
_distro=2.0.100825
_channel=development
pkgdesc="Native Rust Discord client, alpha build (needs Discord alpha channel access)"
arch=('x86_64')
url="https://sunbird.tools/"
license=('LicenseRef-custom')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'gcc-libs' 'glib2' 'libcups' 'libpulse'
         'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
         'libxkbcommon-x11' 'libxrandr' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs')
optdepends=('discord-phoenix-sunbird: Sunbird plugin runtime and access-gate loader')
makedepends=('brotli')
provides=('discord-phoenix')
conflicts=('discord-phoenix')
options=('!strip' '!debug')
install=$pkgname.install
# The package is Discord's own Phoenix build (the one Sunbird recommends, from
# update.sunbird.tools/discord.json) from Discord's package host, with the checksum Sunbird lists.
_distrourl="https://${_channel}.dl2.discordapp.net/distro/phoenix/${_channel}/linux/x64/${_distro}/full.distro"
source=("discord-phoenix-${pkgver}.distro::$_distrourl"
        "discord-phoenix.desktop"
        "com.discord.libdiscord-16.png"
        "com.discord.libdiscord-24.png"
        "com.discord.libdiscord-32.png"
        "com.discord.libdiscord-48.png"
        "com.discord.libdiscord-64.png"
        "com.discord.libdiscord-128.png"
        "com.discord.libdiscord-256.png"
        "com.discord.libdiscord-512.png")
sha256sums=('0d7c2f8b1e672ef96e0ed293e3a52b7ff204bc97ee136a5787fdfe57bdda5402'
            '5e6b531ac59351975b0bfa7780897bc44ba73d857ccffb19fa90db0e27439fe2'
            '161642680b20e55521d1fcabc9e4a6b8e6dd274b166c66b986b3b37ed4c68ffc'
            '3abf7f0dcce8d9eab71effc2970078fdfa8c67ed680da3153d2c9ede03636293'
            'd4eb411c53727780bc4bb5620b4830c33b5d76d8a8266c0fde564e21530b0800'
            '4063bc4aa0a697e5c405a87e3d3d1475054a641ec296482c14dd984cb379560a'
            'c64eaeb81908a3421ed7ba6da6cdd3077952d5f054a16357cac7abfc7e7558fe'
            'a3035879b73a7bd91385f29f5e26afb6375c1d4e448a29c718357efa0c6cd56a'
            'dcc1ecc14eef35bd1e518b9e1e1aaa0babe60bdf462d69d53de94d1b02f2d0fd'
            '59cb225ded53710e37dd2e1847e7c9e34ca497bc4887a28f0682be5421b7c107')

prepare() {
	# The package is a brotli-compressed tarball whose "files" directory is the app. It is
	# installed unpacked on purpose: it is not an AppImage, so Discord Phoenix doesn't write
	# its own desktop entry and icons into ~/.local/share, which would duplicate this
	# package's launcher (and bypass the Sunbird wrapper).
	cd "$srcdir"
	mkdir -p app
	brotli -dc "discord-phoenix-${pkgver}.distro" | tar -x -C app --strip-components=1 files
}

package() {
	install -d "$pkgdir/opt/discord-phoenix" "$pkgdir/usr/share"
	cp -a "$srcdir/app" "$pkgdir/opt/discord-phoenix/usr"
	# Hicolor icons and docs belong in /usr/share; the image's own desktop entry is
	# replaced by ours.
	if [[ -d "$pkgdir/opt/discord-phoenix/usr/share/icons" ]]; then
		mv "$pkgdir/opt/discord-phoenix/usr/share/icons" "$pkgdir/usr/share/icons"
	fi
	mv "$pkgdir/opt/discord-phoenix/usr/share/doc" "$pkgdir/usr/share/doc"
	rm -rf "$pkgdir/opt/discord-phoenix/usr/share"
	install -Dm644 "$pkgdir/usr/share/doc/discord-phoenix/ThirdPartyNotices.html" \
		"$pkgdir/usr/share/licenses/$pkgname/ThirdPartyNotices.html"
	install -d "$pkgdir/usr/bin"
	ln -s /opt/discord-phoenix/usr/bin/discord-phoenix "$pkgdir/usr/bin/discord-phoenix"
	# Named after the window's app_id (com.discord.libdiscord): on Wayland, KDE and others match a
	# running window to its launcher by that name, not by StartupWMClass.
	install -Dm644 "$srcdir/discord-phoenix.desktop" \
		"$pkgdir/usr/share/applications/com.discord.libdiscord.desktop"
	# Phoenix 2.0.100825+ no longer ships its hicolor icons, so they are kept in this repo.
	local _size
	for _size in 16 24 32 48 64 128 256 512; do
		install -Dm644 "$srcdir/com.discord.libdiscord-$_size.png" \
			"$pkgdir/usr/share/icons/hicolor/${_size}x${_size}/apps/com.discord.libdiscord.png"
	done
}
