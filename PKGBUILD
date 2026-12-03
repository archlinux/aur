# Maintainer: Alexis Rossfelder <rossfelderalexis@gmail.com>
pkgname=discord-phoenix-sunbird
epoch=1
pkgver=0.1.0.2383
pkgrel=2
_build=gef01fa9
_loader=2026.12.03.0542-281386d
_sunbird=281386da39b287c04add596d8d632878f1014ff7
pkgdesc="Native Rust Discord client (alpha) with the Sunbird plugin runtime preloaded"
arch=('x86_64')
url="https://sunbird.tools/"
license=('LicenseRef-custom' 'EUPL-1.2')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'gcc-libs' 'glib2' 'libcups' 'libpulse'
         'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
         'libxkbcommon-x11' 'libxrandr' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs')
makedepends=('cargo')
provides=('discord-phoenix')
conflicts=('discord-phoenix' 'discord-phoenix-bin' 'discord-phoenix-sunbird-bin')
replaces=('discord-phoenix-sunbird-bin')
options=('!strip' '!debug')
# The AppImage comes from the third-party mirror sunbird.tools links to (not run by
# Discord or by this package); its checksum is the one sunbird.tools lists. Discord
# publishes no official download for it.
# The loader is Sunbird's (EUPL-1.2) LD_PRELOAD runtime. It is built here from the Sunbird
# commit that matches the loader version sunbird.tools publishes (_loader), so the source is
# pinned by commit and checksum. Nothing is patched on disk: the launcher preloads the
# loader, as Sunbird's own does.
_mirror="https://dl.redeem.saarland/desktop/${_build}"
source=("discord-phoenix-${pkgver}.AppImage::$_mirror/linux-x64.AppImage"
        "sunbird-$_sunbird.tar.gz::https://github.com/sunbird-tools/sunbird/archive/$_sunbird.tar.gz"
        "discord-phoenix.desktop"
        "discord-phoenix.sh")
noextract=("discord-phoenix-${pkgver}.AppImage")
sha256sums=('7e7680a32883220320924fa1b086624b41de2303f8e218d21f86723fc916d359'
            '51b4a959578aa5c23faa160801f29298d2c4a3c315b9da444831de0d0367d473'
            '3cdbfd3335030f85ae0f10ba5ce72cfd687d294bc80eaf0c42fcb70f5e6657c0'
            'c582ff7ec775c6d398ec2b4e4101a62ded6557b522382054d5116f8b10486a75')

prepare() {
	# Only the AppImage runtime runs here, to unpack the image. It is installed unpacked
	# on purpose: run as an AppImage, Discord Phoenix writes its own desktop entry and
	# icons into ~/.local/share, which duplicates this package's launcher (and bypasses
	# the Sunbird wrapper).
	chmod +x "$srcdir/discord-phoenix-${pkgver}.AppImage"
	cd "$srcdir"
	./discord-phoenix-${pkgver}.AppImage --appimage-extract >/dev/null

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
	cp -a "$srcdir/squashfs-root/usr" "$pkgdir/opt/discord-phoenix/usr"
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
