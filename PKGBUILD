# Maintainer: jackssrt <jack at jackssrt dot com>
pkgname=stash-clipboard-git
pkgver=0.5.3.r4.gecd13fe
pkgrel=1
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
	cd "$pkgname" || return 1
	# cutting off 'v' prefix that presents in the git tag
	# upstream tags releases lightly, so --tags is required for git describe
	# to see them; it otherwise falls back to the last annotated tag
	git describe --tags --long --abbrev=7 --dirty |
		sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

# Rust target triple for the package architecture; arch= above lists the only
# targets this recipe supports
_rust_target() {
	case "$CARCH" in
		x86_64 | aarch64) echo "$CARCH-unknown-linux-gnu" ;;
		*)
			echo "unsupported architecture: $CARCH" >&2
			return 1
			;;
	esac
}

prepare() {
	cd "$pkgname" || return 1
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(_rust_target)"
}

build() {
	cd "$pkgname" || return 1
	export RUSTUP_TOOLCHAIN=stable
	# makepkg appends $LTOFLAGS to CFLAGS when OPTIONS enables lto; cc-rs then
	# compiles the vendored sqlite3.c as slim-LTO bitcode that the rust-lld
	# link cannot resolve ("undefined symbol: sqlite3_*")
	export CFLAGS="${CFLAGS:-}"
	CFLAGS="${CFLAGS//-flto=auto/}"
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release --all-features
}

package() {
	cd "$pkgname" || return 1

	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/stash"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	# upstream dispatches on argv[0]: the wl-copy/stash-copy and wl-paste/stash-paste
	# names route to the built-in wl-clipboard-rs front ends. The wl-* names belong
	# to wl-clipboard and wl-clipboard-rs in Arch, so ship the namespaced links
	ln -s stash "${pkgdir}/usr/bin/stash-copy"
	ln -s stash "${pkgdir}/usr/bin/stash-paste"
}
