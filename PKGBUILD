# Maintainer: jackssrt <jack at jackssrt dot com>
pkgname=stash-clipboard-git
pkgver=0.5.3.r4.gecd13fe
pkgrel=1
epoch=
pkgdesc="Wayland clipboard manager with fast persistent history and multi-media support"
arch=("x86_64" "aarch64")
url="https://github.com/notashelf/stash"
license=("MPL-2.0")
depends=(gcc-libs)
makedepends=(git rust)
checkdepends=()
optdepends=(
	"wl-clipboard-rs: provides the wl-copy and wl-paste names as a drop-in for wl-clipboard"
	"pass: fetches the encryption passphrase for STASH_ENCRYPTION_PASSPHRASE_COMMAND"
)
provides=("stash-clipboard")
conflicts=("stash-clipboard")

source=("$pkgname::git+${url}.git")
sha256sums=("SKIP")

pkgver() {
	cd "$pkgname"
	# cutting off 'v' prefix that presents in the git tag
	# upstream tags releases lightly, so --tags is required for git describe
	# to see them; it otherwise falls back to the last annotated tag
	git describe --tags --long --abbrev=7 --dirty |
		sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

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
	cd "$pkgname"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(_rust_target)"
}

build() {
	cd "$pkgname"
	export RUSTUP_TOOLCHAIN=stable
	# makepkg appends $LTOFLAGS to CFLAGS when OPTIONS enables lto; cc-rs then
	# compiles the vendored sqlite3.c as slim-LTO bitcode that the rust-lld
	# link cannot resolve ("undefined symbol: sqlite3_*")
	export CFLAGS="${CFLAGS:-}"; CFLAGS="${CFLAGS//-flto=auto/}"
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release --all-features
}

package() {
	cd "$pkgname"

	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/stash"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	# upstream dispatches on argv[0]: the wl-copy/stash-copy and wl-paste/stash-paste
	# names route to the built-in wl-clipboard-rs front ends. The wl-* names belong
	# to wl-clipboard and wl-clipboard-rs in Arch, so ship the namespaced links
	ln -s stash "${pkgdir}/usr/bin/stash-copy"
	ln -s stash "${pkgdir}/usr/bin/stash-paste"
}
