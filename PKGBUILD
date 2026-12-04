# Maintainer: jackssrt <jack at jackssrt dot com>
pkgname=stash-clipboard
pkgver=0.5.3
pkgrel=1
epoch=
pkgdesc="Wayland clipboard manager with fast persistent history and multi-media support"
arch=("x86_64" "aarch64")
url="https://github.com/notashelf/stash"
license=("MPL-2.0")
depends=(gcc-libs)
makedepends=(rust)
checkdepends=()
optdepends=(
	"wl-clipboard-rs: provides the wl-copy and wl-paste names as a drop-in for wl-clipboard"
	"pass: fetches the encryption passphrase for STASH_ENCRYPTION_PASSPHRASE_COMMAND"
)

source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=("f4d665bc64e94b010b1b784bc1d7590ff6a01105c32c309d34ea2dbce1077685")

# host tuple of the machine makepkg runs on; keep arch= in sync with the
# targets this maps uname -m to
_rust_target() {
	case "$(uname -m)" in
		x86_64) echo x86_64-unknown-linux-gnu ;;
		aarch64) echo aarch64-unknown-linux-gnu ;;
		i686 | i386) echo i686-unknown-linux-gnu ;;
		armv7h) echo armv7-unknown-linux-gnueabihf ;;
		armv8h) echo armv8-unknown-linux-gnueabihf ;;
		*) echo "$(uname -m)-unknown-linux-gnu" ;;
	esac
}

prepare() {
	# the tag archive extracts to stash-$pkgver, the crate name differs
	cd "$srcdir/stash-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(_rust_target)"
}

build() {
	cd "$srcdir/stash-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	# makepkg appends $LTOFLAGS to CFLAGS when OPTIONS enables lto; cc-rs then
	# compiles the vendored sqlite3.c as slim-LTO bitcode that the rust-lld
	# link cannot resolve ("undefined symbol: sqlite3_*")
	export CFLAGS="${CFLAGS:-}"; CFLAGS="${CFLAGS//-flto=auto/}"
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release --all-features
}

package() {
	cd "$srcdir/stash-$pkgver"

	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/stash"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	# upstream dispatches on argv[0]: the wl-copy/stash-copy and wl-paste/stash-paste
	# names route to the built-in wl-clipboard-rs front ends. The wl-* names belong
	# to wl-clipboard and wl-clipboard-rs in Arch, so ship the namespaced links
	ln -s stash "${pkgdir}/usr/bin/stash-copy"
	ln -s stash "${pkgdir}/usr/bin/stash-paste"
}