# Maintainer: Alexis Rossfelder <rossfelderalexis@gmail.com>
pkgname=discord-phoenix-sunbird
epoch=1
pkgver=0.1.0.2498
pkgrel=1
_distro=2.0.1
_loader=2026.12.06.0103-54433f4
_sunbird=54433f4ea800e0b234d1e1b748f8057f62fd5dc3
pkgdesc="Native Rust Discord client (alpha) with the Sunbird plugin runtime preloaded"
arch=('x86_64')
url="https://sunbird.tools/"
license=('LicenseRef-custom' 'EUPL-1.2')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'gcc-libs' 'glib2' 'libcups' 'libpulse'
         'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
         'libxkbcommon-x11' 'libxrandr' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs')
makedepends=('brotli' 'cargo')
provides=('discord-phoenix')
conflicts=('discord-phoenix' 'discord-phoenix-bin' 'discord-phoenix-sunbird-bin')
replaces=('discord-phoenix-sunbird-bin')
options=('!strip' '!debug')
# The package is Discord's own Phoenix build (the one Sunbird recommends, from
# update.sunbird.tools/discord.json) from Discord's package host, with the checksum Sunbird lists.
_distrourl="https://development.dl2.discordapp.net/distro/phoenix/development/linux/x64/${_distro}/full.distro"
# The loader is Sunbird's (EUPL-1.2) LD_PRELOAD runtime. It is built here from the Sunbird
# commit that matches the loader version sunbird.tools publishes (_loader), so the source is
# pinned by commit and checksum. Nothing is patched on disk: the launcher preloads the
# loader, as Sunbird's own does.
source=("discord-phoenix-${pkgver}.distro::$_distrourl"
        "sunbird-$_sunbird.tar.gz::https://github.com/sunbird-tools/sunbird/archive/$_sunbird.tar.gz"
        "discord-phoenix.desktop"
        "discord-phoenix.sh")
sha256sums=('1c12ce8e1bc7c5b6a90bcc2de2cf85f51de03947c76538f117e437ce8fa523d7'
            'd7f26a12860fd6aeecfb6d9c94369d8cd7785cd0137b62b8a736acd8f62640e5'
            '3cdbfd3335030f85ae0f10ba5ce72cfd687d294bc80eaf0c42fcb70f5e6657c0'
            'c582ff7ec775c6d398ec2b4e4101a62ded6557b522382054d5116f8b10486a75')

prepare() {
	# The package is a brotli-compressed tarball whose "files" directory is the app. It is
	# installed unpacked on purpose: it is not an AppImage, so Discord Phoenix doesn't write
	# its own desktop entry and icons into ~/.local/share, which would duplicate this
	# package's launcher (and bypass the Sunbird wrapper).
	cd "$srcdir"
	mkdir -p app
	brotli -dc "discord-phoenix-${pkgver}.distro" | tar -x -C app --strip-components=1 files

	cd "$srcdir/sunbird-$_sunbird"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
	cd "$srcdir/sunbird-$_sunbird"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release -p phoenix-loader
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
	install -Dm644 "$srcdir/sunbird-$_sunbird/LICENSE" \
		"$pkgdir/usr/share/licenses/$pkgname/LICENSE-EUPL-1.2"
	install -Dm755 "$srcdir/sunbird-$_sunbird/target/release/libphoenix.so" \
		"$pkgdir/usr/lib/discord-phoenix/libphoenix.so"
	install -Dm755 "$srcdir/discord-phoenix.sh" "$pkgdir/usr/bin/discord-phoenix"
	install -Dm644 "$srcdir/discord-phoenix.desktop" \
		"$pkgdir/usr/share/applications/discord-phoenix.desktop"
}
