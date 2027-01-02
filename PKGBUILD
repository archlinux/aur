# Maintainer: pulec <pulec on irc.libera.chat>
# Bugs: https://github.com/Pulecz/blik/issues
# Vibecoded: pulec had it written by
# Claude Opus 4.8, Claude Fable 5, Claude Fable 5.2, Claude Opus 5.5 and Claude Opus 5.6,
# following llm_slop_rules. It may contain hallucinated code; read it before you build it.
pkgname=blik
pkgver=0.8.13
pkgrel=1
pkgdesc='Fast keyboard-driven culling viewer for pictures and videos (vibecoded)'
arch=('x86_64')
url='https://github.com/Pulecz/blik'
license=('GPL-3.0-or-later')

# What to build: everything (the default), everything but videos, the plain viewer, or the features you name:
#   BLIK_BUILD=pictures makepkg -si
#   BLIK_BUILD=minimal makepkg -si
#   BLIK_BUILD="turbo jxl comics" makepkg -si
# Every feature, what it needs and why: https://github.com/Pulecz/blik/blob/main/docs/building.md
_pictures=(turbo avif-out heif libwebp png-squeeze jxl ipc http chrome-icons wasm comics)
case ${BLIK_BUILD:-all} in
	all) _features=("${_pictures[@]}" video) ;;
	pictures) _features=("${_pictures[@]}") ;;
	minimal) _features=() ;;
	*) read -ra _features <<< "$BLIK_BUILD" ;;
esac

# Most of these are opened while blik runs, so namcap says "may not be needed"; they are (docs/building.md).
depends=('glibc' 'libgcc' 'hicolor-icon-theme' 'wayland' 'libxkbcommon' 'vulkan-icd-loader')
makedepends=('git' 'cargo')
for _f in "${_features[@]}"; do
	case $_f in
		turbo) depends+=('libjpeg-turbo') ;;
		heif) depends+=('libheif>=1.20') ;;
		libwebp) depends+=('libwebp') ;;
		png-squeeze) depends+=('libdeflate') ;;
		jxl) depends+=('libjxl') ;;
		comics) depends+=('libarchive') ;;
		video) depends+=('mpv' 'libglvnd') ;;
		wasm) makedepends+=('rust-wasm') ;;
		avif-out | ipc | http | chrome-icons) ;;
		*) echo "BLIK_BUILD: blik has no feature '$_f'; the builds are all, pictures and minimal" >&2; exit 1 ;;
	esac
done
optdepends=('vulkan-driver: [perf] renderer = "vulkan", the default of a build without videos'
            'vulkan-swrast: blik --no-gpu, which draws with the processor'
            'libxcursor: a desktop on X11'
            'libxi: a desktop on X11'
            'libxkbcommon-x11: a desktop on X11'
            'wl-clipboard: copy a picture or its path'
            'desktop-file-utils: another of the three icons')
options=('!debug' '!lto') # ring compiles C, and Rust's linker cannot read GCC's LTO objects
source=("git+$url.git#tag=v$pkgver")
sha256sums=('718d7b0dc7a4a7798b1d359c2d3a27ee316d4256dd8858a246720a84c453a5db')

_has() { [[ " ${_features[*]} " == *" $1 "* ]]; }

prepare() {
	cd "$pkgname"
	export RUSTUP_TOOLCHAIN=stable CARGO_HOME="$srcdir/cargo-home"
	cargo fetch --locked --target host-tuple
}

build() {
	cd "$pkgname"
	export RUSTUP_TOOLCHAIN=stable CARGO_HOME="$srcdir/cargo-home" CARGO_TARGET_DIR=target
	export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/"
	cargo build --frozen --release --package blik --no-default-features --features "${_features[*]}"
	if _has jxl; then cargo build --frozen --release --package blik-jxl; fi
}

check() {
	cd "$pkgname"
	export RUSTUP_TOOLCHAIN=stable CARGO_HOME="$srcdir/cargo-home" CARGO_TARGET_DIR=target CARGO_INCREMENTAL=0
	# the libraries are not optimized for the tests: that halves the compiling
	local plain='profile.dev.package."*".opt-level=0' feats skip=()
	feats=$(printf 'blik/%s,' "${_features[@]}")
	(( ${#_features[@]} )) || feats=
	if _has jxl; then cargo build --frozen --package blik-jxl --config "$plain"; else skip=(--exclude blik-jxl); fi
	cargo test --frozen --workspace "${skip[@]}" --no-default-features --features "${feats%,}" --config "$plain"
}

package() {
	cd "$pkgname"
	local doc="$pkgdir/usr/share/doc/$pkgname" apps="$pkgdir/usr/share/applications"
	install -Dm755 "target/release/$pkgname" -t "$pkgdir/usr/bin/"
	if _has jxl; then install -Dm755 target/release/libblik_jxl.so -t "$pkgdir/usr/lib/$pkgname/"; fi
	install -Dm644 crates/blik-core/default-config.toml "$doc/config.toml.example"
	install -Dm644 README.md MANUAL.md -t "$doc/"
	install -Dm644 pkg/blik.1 -t "$pkgdir/usr/share/man/man1/"
	install -Dm644 pkg/blik.desktop pkg/blik-link.desktop -t "$apps/"
	install -Dm644 pkg/icons/*.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
	install -Dm644 crates/blik/assets/LICENSE-* -t "$pkgdir/usr/share/licenses/$pkgname/"
	# a build without videos or comic books does not offer itself for them
	_has video || sed -i -E '/^MimeType=/s#(video/[^;]*|application/(vnd\.rn-realmedia|vnd\.ms-asf|mxf));##g' "$apps/blik.desktop"
	_has comics || sed -i -E '/^MimeType=/s#application/(vnd\.comicbook|x-cb)[^;]*;##g' "$apps/blik.desktop"
}
