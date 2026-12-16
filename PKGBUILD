# Maintainer: Snowy-Fluffy <snowy.lnnk@gmail.com>

# prevent excessive memory usage
export DEBUG_CFLAGS="-g1"
export DEBUG_CXXFLAGS="-g1"

: ${_branch:=main}
: ${_commit=}

_pkgname=exdesktop
pkgname="$_pkgname-git"
pkgver=7.5.1.3.r5.ga54cafc8
pkgrel=2
pkgdesc='Unofficial Telegram Desktop fork with exteraGram features, channel feed and Python plugins (git version)'
arch=('x86_64')
url='https://github.com/metawka/exDesktop'
license=('GPL-3.0-or-later WITH OpenSSL-exception')
depends=(
	'abseil-cpp'
	'ada'
	'cairo'
	'ffmpeg'
	'fontconfig'
	'glib2'
	'glibc'
	'hicolor-icon-theme'
	'hunspell'
	'kcoreaddons'
	'libavif'
	'libfido2'
	'libgcc'
	'libheif'
	'libjpeg-turbo'
	'libjxl'
	'libpipewire'
	'libsrtp'
	'libstdc++'
	'libvpx'
	'libx11'
	'libxcb'
	'libxcomposite'
	'libxdamage'
	'libxext'
	'libxfixes'
	'libxkbcommon'
	'libxrandr'
	'libxtst'
	'lz4'
	'minizip'
	'openal'
	'openh264'
	'openssl'
	'opus'
	'pango'
	'pipewire'
	'python'
	'qt6-base'
	'qt6-declarative'
	'qt6-imageformats'
	'qt6-svg'
	'qt6-wayland'
	'rnnoise'
	'xxhash'
	'zlib'
)
makedepends=(
	'boost'
	'boost-libs'
	'cargo'
	'cmake'
	'git'
	'glib2-devel'
	'gobject-introspection'
	'gperf'
	'libtg_owt'
	'microsoft-gsl'
	'ninja'
	'qt6-shadertools'
	'range-v3'
	'tl-expected'
	'vulkan-headers'
)
optdepends=(
	'webkit2gtk-4.1: embedded browser features provided by webkit2gtk-4.1 (gtk3)'
	'webkitgtk-6.0: embedded browser features provided by webkitgtk-6.0 (gtk4)'
	'xdg-desktop-portal: desktop integration'
)
provides=("$_pkgname=${pkgver%%.r*}")
# Ships the same org.telegram.desktop files and /usr/bin/Telegram as these.
conflicts=("$_pkgname" "$_pkgname-bin" 'telegram-desktop')
options=('!lto')

_pkgsrc=exDesktop
_pkgsrc_td=telegram-tdlib
_pkgsrc_we=wallet-engine
# The commit of tdlib with the tde2e library that the project builds against,
# see Telegram/build/docker/centos_env/Dockerfile.
_td_commit=51743dfd01dff6179e2d8f7095729caa4e2222e9
# The Rust libraries that upstream builds into one tdesktop_rust archive, and
# the desktop-app/patches commit that carries the wallet-engine patch, all
# pinned the same way in that Dockerfile.
_tlottie_commit=92df98dc209bc39b1e567ec74a8c86a0af5239de
_we_commit=e59e0d89d7ee90c388bf36e3334c5b276f396697
_tinyasr_commit=e034289132667fa8e87dd8d474a4dc59d447b2dc
_tinylid_commit=dc720ee2289ff0cbf5959a888294be1b928ac072
_tmath_commit=07d318749f99f6fb876d94191fb816595eb32eb3
_tmarkdown_commit=dd7cf4866be733acc1e22becc257143f4720c198
_patches_commit=cb0462cbe5e54f7db94d91a5986ecd32ce65943b

source=(
	"$_pkgsrc"::"git+$url.git${_commit:+#commit=$_commit}${_commit:-${_branch:+#branch=$_branch}}"
	"$_pkgsrc_td"::"git+https://github.com/tdlib/td.git#commit=$_td_commit"
	"tlottie"::"git+https://github.com/dkaraush/tlottie.git#commit=$_tlottie_commit"
	"$_pkgsrc_we"::"git+https://github.com/i582/wallet-engine.git#commit=$_we_commit"
	"tinyasr"::"git+https://github.com/dkaraush/tinyasr.git#commit=$_tinyasr_commit"
	"tinylid"::"git+https://github.com/dkaraush/tinylid.git#commit=$_tinylid_commit"
	"tmath"::"git+https://github.com/desktop-app/tmath.git#commit=$_tmath_commit"
	"tmarkdown"::"git+https://github.com/desktop-app/tmarkdown.git#commit=$_tmarkdown_commit"
	"wallet-engine-$_patches_commit.patch::https://github.com/desktop-app/patches/raw/$_patches_commit/wallet-engine.patch"
)
sha256sums=('SKIP'
            '142098b7cb73193e14c5b37b014ee8f95e92ceceb4558cf5a89b7f8292d8b0c9'
            'e314c632a3d2029ad41e1dabdb978fd5b90e3dea1c1fca57d58a407b6c68b4b7'
            'b930f701b1ab75075f3239b8bcdd3896eaa560f22e98d878bc0d5c846e8e895c'
            '21466c392c99058eef7356e00b92c9ef52482ee815fffef99049d3eb9e496ec7'
            '73213bfaae033d9765c5af02a9119ad5891a0b19662da8263d7f78e402e7635b'
            'aff05a83c0e19c1d7053b19a44d0bc8a685c38dbc85da934883262d649ec73a0'
            '9de6f5a9473a56426b92a460884273abe60234c057ea5db7883cc52eea5c83c3'
            '47dcde3477e056de86ba13c8cf55eadf4b1309d0e904bbe06ab0592f0fbe2cfe')

prepare() {
	local _target="$(rustc -vV | sed -n 's/^host: //p')"

	# tdesktop requires a massive patch against wallet-engine.
	cd "$_pkgsrc_we"
	patch -Np1 -i "$srcdir/wallet-engine-$_patches_commit.patch"
	# The serde pin that upstream applies in its Dockerfile.
	sed -i 's/1.0.229/1.0.228/' Cargo.toml crates/ton-connect-client/Cargo.toml crates/ton-connect-core/Cargo.toml
	cargo fetch --locked --manifest-path bindgen/cpp/bindgen/Cargo.toml --target "$_target"
	cd ..

	# Every Rust library goes into one archive, the way the tdesktop_rust stage
	# of upstream's Dockerfile builds it: each staticlib carries its own copy of
	# the Rust standard library, and two of them do not link together.
	rm -rf tdesktop_rust
	cargo new --lib --vcs none tdesktop_rust
	cd tdesktop_rust
	printf 'pub use ::tlottie;\npub use ::wallet_engine;\npub use ::tinyasr;\npub use ::tinylid;\npub use ::tmath_c;\npub use ::tmarkdown_c;\n' > src/lib.rs
	cargo add --path ../tlottie --features c-api
	cargo add --path "../$_pkgsrc_we"
	cargo add --path ../tinyasr --features c-api
	cargo add --path ../tinylid --features c-api
	cargo add --path ../tmath/ffi
	cargo add --path ../tmarkdown/ffi
	cargo fetch --target "$_target"
	cd ..

	cd "$_pkgsrc"

	# These come from the system packages.
	local lib
	for lib in GSL expected hunspell kcoreaddons libfido2 lz4 range-v3 xxHash; do
		git submodule deinit -f "Telegram/ThirdParty/$lib" 2>/dev/null || true
		git config "submodule.Telegram/ThirdParty/$lib.update" none
	done
	git submodule update --init --recursive --depth=1

	# TelegramWidgetHelper's Rust library, which cmake builds with cargo.
	cargo fetch --locked --manifest-path Telegram/ThirdParty/twidget/rust/Cargo.toml --target "$_target"
}

pkgver() {
	cd "$_pkgsrc"
	git describe --long --tags --match 'v[0-9]*' \
		| sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
	# Build tdesktop_rust
	pushd tdesktop_rust
	cargo rustc --frozen --lib --release --crate-type staticlib --crate-type cdylib
	install -Dm644 target/release/libtdesktop_rust.a -t "$srcdir/deps/lib/"
	install -Dm644 ../tlottie/include/tlottie.h -t "$srcdir/deps/include/tlottie/"
	install -Dm644 ../tinyasr/include/tinyasr.h -t "$srcdir/deps/include/tinyasr/"
	install -Dm644 ../tinylid/include/tinylid.h -t "$srcdir/deps/include/tinylid/"
	install -Dm644 ../tmath/include/tmath.h -t "$srcdir/deps/include/tmath/"
	cp -r ../tmath/replay/. "$srcdir/deps/include/tmath/"
	install -Dm644 ../tmarkdown/include/tmarkdown.h -t "$srcdir/deps/include/tmarkdown/"
	install -d "$srcdir/deps/include/wallet_engine"
	cargo run --frozen --manifest-path "../$_pkgsrc_we/bindgen/cpp/bindgen/Cargo.toml" -- \
		--library --out-dir "$srcdir/deps/include/wallet_engine" \
		target/release/libtdesktop_rust.so
	popd

	# Build tde2e
	cmake -S "$_pkgsrc_td" -B build_tde2e \
		-G Ninja \
		-DCMAKE_BUILD_TYPE=None \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DTD_E2E_ONLY=ON \
		-DBUILD_SHARED_LIBS=OFF \
		-DBUILD_TESTING=OFF \
		-Wno-dev
	cmake --build build_tde2e
	DESTDIR="$srcdir/deps" cmake --install build_tde2e

	# The official API key that Telegram uses for its snap builds, the same one
	# the telegram-desktop package in the official repositories uses:
	# https://github.com/telegramdesktop/tdesktop/blob/8fab9167beb2407c1153930ed03a4badd0c2b59f/snap/snapcraft.yaml#L87-L88
	cmake -S "$_pkgsrc" -B build \
		-G Ninja \
		-DCMAKE_BUILD_TYPE=None \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCMAKE_INSTALL_LIBEXECDIR=lib \
		-DCMAKE_PREFIX_PATH="$srcdir/deps/usr;$srcdir/deps" \
		-Dtde2e_DIR="$srcdir/deps/usr/lib/cmake/tde2e" \
		-DDESKTOP_APP_DISABLE_AUTOUPDATE=ON \
		-DDESKTOP_APP_DISABLE_CRASH_REPORTS=ON \
		-DTDESKTOP_API_ID=611335 \
		-DTDESKTOP_API_HASH=d524b414d21f4d37f08684c1df41ac9c \
		-Wno-dev
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build

	# The Python plugin engine looks for its host scripts here.
	install -d "$pkgdir/usr/share/exDesktop/python/extera"
	cp -r --no-preserve=ownership "$_pkgsrc/Telegram/SourceFiles/exd/python/." \
		"$pkgdir/usr/share/exDesktop/python/extera/"
	find "$pkgdir/usr/share/exDesktop" -name __pycache__ -type d -prune -exec rm -rf {} +

	install -Dm644 "$_pkgsrc/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
