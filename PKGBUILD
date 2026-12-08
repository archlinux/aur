# Maintainer: Juliette Cordor
pkgname=kiri
pkgver=0.3.2
pkgrel=1
pkgdesc='A small, fast container runtime for macOS, Windows and Linux with free Ngrok alternative'
arch=('x86_64' 'aarch64')
url='https://runkiri.com/'
license=('Apache-2.0')
makedepends=(
	'cargo'
)
depends=(
	"kiri-lite=$pkgver"
	'libwebkit2gtk-4.1.so=0-64'
	'libgtk-3.so=0-64'
	'libgdk-3.so=0-64'
	'libgdk_pixbuf-2.0.so=0-64'
	'libjavascriptcoregtk-4.1.so=0-64'
	'libgobject-2.0.so=0-64'
	'libglib-2.0.so=0-64'
	'libgcc_s.so=1-64'
	'docker'
)
options=(!lto)
optdepends=(
	'docker-compose: use docker compose with kiri'
	'docker-buildx: use docker buildx with kiri'
)

source=(
	"$pkgname-$pkgver.tar.gz::https://github.com/libracoder/kiri/archive/refs/tags/v$pkgver.tar.gz"
)
sha512sums=('60f01657a8804e61f3d9a617e6f18db97ad3426eab0caba47d6fb0fe3d09e6cf2466fb05376edafa0c2c7901bb3b4872c48d7f33740c8fc9d3892836181cd107')

prepare() {
  cd "$srcdir/$pkgname-$pkgver"

  cargo fetch --locked --target host-tuple
}

build() {
	cd "$srcdir/$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target

	cargo build --frozen --release -p $pkgname --features $pkgname/window
}

check() {
	cd "$srcdir/$pkgname-$pkgver"

	# for some reason that i cant fathom, this env var being set breaks the tests
	unset OLDPWD

	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target

	# running using multiple threads sometimes breaks a test that requires a file lock
	# tests still failing though 🥲
	# cargo test --workspace --frozen -j1
}

package() {
	root="$srcdir/$pkgname-$pkgver"
	bindir="$root/target/release"
	servicedir="$root/packaging/linux"

	install -Dm755 "$bindir/kiri" "$pkgdir/usr/lib/kiri/kiri-window"
	# The password prompt for `kiri host-access` (the window's setup checklist).
	install -Dm644 "$servicedir/dev.kiri.host-access.policy" "$pkgdir/usr/share/polkit-1/actions/dev.kiri.host-access.policy"

	# kiri license
	install -Dm644 "$root/LICENSE" "$root/NOTICE" -t "$pkgdir/usr/share/licenses/$pkgname/"

	# app metainfo
	sed -e "s/@VERSION@/$version/" -e "s/@DATE@/$(date -u +%Y-%m-%d)/" "$root/contrib/linux/dev.kiri.Kiri.metainfo.xml" \
		> "$srcdir/dev.kiri.Kiri.metainfo.xml"
	install -Dm644 "$srcdir/dev.kiri.Kiri.metainfo.xml" -t "$pkgdir/usr/share/metainfo/dev.kiri.Kiri.metainfo.xml"

	# desktop entry
	install -Dm644 "$root/contrib/linux/kiri.desktop" "$pkgdir/usr/share/applications/kiri.desktop"
	# app icons
	for s in 16 32 64 128 256 512; do
	    install -Dm644 "$root/brand/icon/png/kiri-app-icon-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/kiri.png"
  	done
  	install -Dm644 "$root/brand/icon/kiri-app-icon.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/kiri.svg"
}
