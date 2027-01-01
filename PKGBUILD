# Maintainer: ARKye03 <rafa03-dev@proton.me>

pkgname=gunwale-browser-git
_pkgname=gunwale
pkgver=1.0.0beta.8.r3.ge14d2fe
pkgrel=1
pkgdesc="Lightweight, minimalist web browser built on WebKitGTK"
arch=('x86_64')
url="https://github.com/Hansolox80/gunwale"
license=('MIT')
depends=(
	'cairo'
	'dbus'
	'gdk-pixbuf2'
	'glib2'
	'glibc'
	'gtk3'
	'hicolor-icon-theme'
	'libgcc'
	'libsoup3'
	'openssl'
	'webkit2gtk-4.1'
	'xdg-utils'
)
makedepends=('cargo' 'git')
optdepends=(
	'gst-libav: MP4 video (H.264/AAC)'
	'org.freedesktop.secrets: keep the vault key in the system keyring'
	'upower: react to battery and charger changes'
)
provides=('gunwale')
conflicts=('gunwale')
# makepkg's LTO flags break linking the bundled SQLite with rust-lld
options=('!lto' '!debug')
source=("git+$url.git")
sha256sums=('SKIP')

# "1.0.0beta.8" sorts before "1.0.0", "1.0.0.beta.8" would not
pkgver() {
	cd "$_pkgname"
	git describe --long --tags --abbrev=7 | sed 's/^v//;s/-\(alpha\|beta\|rc\)/\1/;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	export RUSTUP_TOOLCHAIN=stable
	cd "$_pkgname"
	cargo fetch --locked --target "$(rustc -vV | sed -n 's|host: ||p')"
}

build() {
	export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
	cd "$_pkgname"
	cargo build --frozen --release
}

check() {
	export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
	cd "$_pkgname"
	cargo test --frozen
}

package() {
	cd "$_pkgname"
	install -Dm755 target/release/gunwale "$pkgdir/usr/bin/gunwale"
	install -Dm644 packaging/linux/gunwale.desktop "$pkgdir/usr/share/applications/gunwale.desktop"
	install -Dm644 assets/icons/logo-32.png "$pkgdir/usr/share/icons/hicolor/32x32/apps/gunwale.png"
	for size in 48 128 256; do
		install -Dm644 "assets/icons/gunwale-$size.png" "$pkgdir/usr/share/icons/hicolor/${size}x$size/apps/gunwale.png"
	done
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 THIRD-PARTY-NOTICES.md "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
}
