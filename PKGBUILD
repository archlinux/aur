# Maintainer: Alexis Rossfelder <alexis.aur@liteapp.fr>
pkgname=discord-phoenix-sunbird
epoch=1
pkgver=2.0.101652
pkgrel=4
_distro=2.0.101652
_channel=stable
_loader=2026.12.26.0103-836e0fd0b
_sunbird=836e0fd0b1f9fcd0f60eaea05a55f3182291bada
pkgdesc="Native Rust Discord client (alpha) with the Sunbird plugin runtime preloaded"
arch=('x86_64')
url="https://sunbird.tools/"
license=('LicenseRef-custom' 'EUPL-1.2')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'libgcc' 'libstdc++' 'glib2' 'gtk3' 'libcups' 'libpulse'
         'libva' 'libx11' 'libxcb' 'libxcomposite' 'libxcursor' 'libxdamage' 'libxext' 'libxfixes'
         'libxkbcommon' 'libxkbcommon-x11' 'libxrandr' 'mesa' 'nspr' 'nss' 'pango' 'pciutils'
         'systemd-libs')
makedepends=('brotli')
provides=('discord-phoenix')
conflicts=('discord-phoenix' 'discord-phoenix-bin' 'discord-phoenix-sunbird-bin')
replaces=('discord-phoenix-sunbird-bin')
options=('!strip' '!debug')
# The package is Discord's own Phoenix build (the one Sunbird recommends, from
# update.sunbird.tools/discord.json) from Discord's package host, with the checksum Sunbird lists.
_distrourl="https://${_channel}.dl2.discordapp.net/distro/phoenix/${_channel}/linux/x64/${_distro}/full.distro"
# The loader is Sunbird's (EUPL-1.2) prebuilt LD_PRELOAD runtime from assets.sunbird.tools, the
# build matching the version sunbird.tools publishes (_loader). Its source is the Sunbird
# commit _sunbird (the one _loader was built from). Nothing is patched on disk: the launcher
# preloads the loader, as Sunbird's own does. The checksum is pinned here, so a loader
# Sunbird publishes after this package was updated fails the check until it is updated.
source=("discord-phoenix-${pkgver}.distro::$_distrourl"
        "libphoenix-${_loader}.so::https://assets.sunbird.tools/plugins/libphoenix-linux-x86_64.so"
        "LICENSE-EUPL-1.2-${_sunbird}::https://raw.githubusercontent.com/sunbird-tools/sunbird/${_sunbird}/LICENSE"
        "discord-phoenix.desktop"
        "discord-phoenix.sh"
        "com.discord.libdiscord-16.png"
        "com.discord.libdiscord-24.png"
        "com.discord.libdiscord-32.png"
        "com.discord.libdiscord-48.png"
        "com.discord.libdiscord-64.png"
        "com.discord.libdiscord-128.png"
        "com.discord.libdiscord-256.png"
        "com.discord.libdiscord-512.png")
sha256sums=('517779a5488151314e0a28b02376509be896c05ecbfe235fd062693bf91a64dd'
            '42016b6e3e1e572b73f66535ac4691fa92c93b2dbdcf6d3b14e1f18e58b8d08c'
            '655cca4a63ddba8508d0657bdb035c76827e92958f0e87a51001616a977bb99b'
            '3cdbfd3335030f85ae0f10ba5ce72cfd687d294bc80eaf0c42fcb70f5e6657c0'
            'c582ff7ec775c6d398ec2b4e4101a62ded6557b522382054d5116f8b10486a75'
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
	install -Dm644 "$srcdir/LICENSE-EUPL-1.2-$_sunbird" \
		"$pkgdir/usr/share/licenses/$pkgname/LICENSE-EUPL-1.2"
	install -Dm755 "$srcdir/libphoenix-${_loader}.so" \
		"$pkgdir/usr/lib/discord-phoenix/libphoenix.so"
	install -Dm755 "$srcdir/discord-phoenix.sh" "$pkgdir/usr/bin/discord-phoenix"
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
