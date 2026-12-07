# Maintainer: Alexis Rossfelder <rossfelderalexis@gmail.com>
pkgname=discord-phoenix-bin
pkgver=0.1.0.2498
pkgrel=1
_distro=2.0.1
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
_distrourl="https://development.dl2.discordapp.net/distro/phoenix/development/linux/x64/${_distro}/full.distro"
source=("discord-phoenix-${pkgver}.distro::$_distrourl"
        "discord-phoenix.desktop")
sha256sums=('1c12ce8e1bc7c5b6a90bcc2de2cf85f51de03947c76538f117e437ce8fa523d7'
            '5e6b531ac59351975b0bfa7780897bc44ba73d857ccffb19fa90db0e27439fe2')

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
