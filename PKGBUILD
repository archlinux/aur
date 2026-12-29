# Maintainer: Koen Hendriks <info@koenhendriks.nl>

pkgname=pastemill
pkgver=0.2.0
pkgrel=1
pkgdesc='Paste text, get it converted: a developer toolbox for the terminal and the tray'
arch=('x86_64' 'aarch64')
url='https://github.com/koenhendriks/pastemill'
license=('MIT')
depends=('glibc' 'libgcc' 'foot' 'wl-clipboard' 'hicolor-icon-theme')
makedepends=('cargo')
checkdepends=('prettier')
optdepends=('prettier: format YAML, HTML, CSS, JavaScript, GraphQL, Markdown, and JSON5'
            'taplo-cli: format TOML'
            'libxml2: format XML'
            'python-sqlparse: format SQL'
            'shfmt: format shell scripts'
            'mago: format PHP'
            'hyprland: the panel that hangs from the bar')
# The release build is stripped, so there is nothing to put in a debug package.
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('94cf68545aeee1f36366c5b33e2591b49f13f0939640ea3b44ca9b96a58b1537')

prepare() {
	cd "$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
	cd "$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
	cargo build --release --frozen
}

check() {
	cd "$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
	# These two run every formatter. Mago is only in the AUR and takes long to
	# build, so they are left to the tests on GitHub.
	cargo test --frozen -- --skip formats_what_it_is_thrown --skip format_explains_itself
}

package() {
	cd "$pkgname-$pkgver"
	install -Dm755 target/release/pastemill "$pkgdir/usr/bin/pastemill"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
	install -Dm644 share/pastemill.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/pastemill.svg"
	install -Dm644 share/pastemill.desktop "$pkgdir/usr/share/applications/pastemill.desktop"
	install -Dm644 share/pastemill-tray.desktop "$pkgdir/etc/xdg/autostart/pastemill-tray.desktop"
}
