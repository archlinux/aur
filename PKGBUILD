# Maintainer: Snowy-Fluffy <snowy.lnnk@gmail.com>

# prevent excessive memory usage
export DEBUG_CFLAGS="-g1"
export DEBUG_CXXFLAGS="-g1"

: ${_branch:=main}
: ${_commit=}

_pkgname=exdesktop
pkgname="$_pkgname-git"
pkgver=7.5.4.1.r13.ge5f576cd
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
	'libdrm' # opened by tg_owt with dlopen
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
	'libepoxy'
	'libva'
	'microsoft-gsl'
	'ninja'
	'protobuf'
	'qt6-shadertools'
	'range-v3'
	'tl-expected'
	'vulkan-headers'
	'yasm'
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
# WebRTC, pinned there as well. It was the package libtg_owt until the official
# telegram-desktop package took it in.
_tg_owt_commit=b0f60203a4348eb4062346a18276170a499f9234
# The Rust libraries that upstream builds into one tdesktop_rust archive, and
# the desktop-app/patches commit that carries the wallet-engine patch and the
# manifest and lockfile of tdesktop_rust, all pinned the same way in that
# Dockerfile.
_tlottie_commit=92df98dc209bc39b1e567ec74a8c86a0af5239de
_we_commit=e59e0d89d7ee90c388bf36e3334c5b276f396697
_tinyasr_commit=bd8e59900de75a18ce1dc0041d6afb703a53c117
_tinylid_commit=dc720ee2289ff0cbf5959a888294be1b928ac072
_tmath_commit=07d318749f99f6fb876d94191fb816595eb32eb3
_tmarkdown_commit=dd7cf4866be733acc1e22becc257143f4720c198
_patches_commit=cd9c2782daac50d674a02c696dae4d257a1ea4b2

source=(
	"$_pkgsrc"::"git+$url.git${_commit:+#commit=$_commit}${_commit:-${_branch:+#branch=$_branch}}"
	"$_pkgsrc_td"::"git+https://github.com/tdlib/td.git#commit=$_td_commit"
	"tg_owt"::"git+https://github.com/desktop-app/tg_owt.git#commit=$_tg_owt_commit"
	"libyuv"::"git+https://gitlab.com/chromiumsrc/libyuv.git"
	"sframe"::"git+https://github.com/cisco/sframe.git"
	"tlottie"::"git+https://github.com/dkaraush/tlottie.git#commit=$_tlottie_commit"
	"$_pkgsrc_we"::"git+https://github.com/i582/wallet-engine.git#commit=$_we_commit"
	"tinyasr"::"git+https://github.com/dkaraush/tinyasr.git#commit=$_tinyasr_commit"
	"tinylid"::"git+https://github.com/dkaraush/tinylid.git#commit=$_tinylid_commit"
	"tmath"::"git+https://github.com/desktop-app/tmath.git#commit=$_tmath_commit"
	"tmarkdown"::"git+https://github.com/desktop-app/tmarkdown.git#commit=$_tmarkdown_commit"
	"wallet-engine-$_patches_commit.patch::https://github.com/desktop-app/patches/raw/$_patches_commit/wallet-engine.patch"
	"tdesktop_rust-$_patches_commit.Cargo.toml::https://github.com/desktop-app/patches/raw/$_patches_commit/tdesktop_rust/Cargo.toml"
	"tdesktop_rust-$_patches_commit.Cargo.lock::https://github.com/desktop-app/patches/raw/$_patches_commit/tdesktop_rust/Cargo.lock"
)
sha256sums=('SKIP'
            '142098b7cb73193e14c5b37b014ee8f95e92ceceb4558cf5a89b7f8292d8b0c9'
            '5a10f98b46344e4e0d950cdd8ea64c0f109f3212ba6f96c5db4ea093cffd9ed7'
            'SKIP'
            'SKIP'
            'e314c632a3d2029ad41e1dabdb978fd5b90e3dea1c1fca57d58a407b6c68b4b7'
            'b930f701b1ab75075f3239b8bcdd3896eaa560f22e98d878bc0d5c846e8e895c'
            '3c0891e1faed6c0a67b8e16c0cafd2e1c927b3664b773a5fb846e21fa8618b47'
            '73213bfaae033d9765c5af02a9119ad5891a0b19662da8263d7f78e402e7635b'
            'aff05a83c0e19c1d7053b19a44d0bc8a685c38dbc85da934883262d649ec73a0'
            '9de6f5a9473a56426b92a460884273abe60234c057ea5db7883cc52eea5c83c3'
            'a5b985ea04c87bd263bcabb9fd7f15a3675fd1596d8fcc862ff18535a02fa808'
            'cc4a0d069a13d1d8cb723875f035508ef98a604601d99d816583e81b18ef8e57'
            '37f3391d46651ef36d960fd7ec11bddf1b6ebffb3154767b0cbbe42a4d2a662c')

prepare() {
	local _target="$(rustc -vV | sed -n 's/^host: //p')"

	# tdesktop requires a massive patch against wallet-engine.
	cd "$_pkgsrc_we"
	patch -Np1 -i "$srcdir/wallet-engine-$_patches_commit.patch"
	# The serde pin that upstream applies in its Dockerfile.
	sed -i 's/1.0.229/1.0.228/' Cargo.toml crates/ton-connect-client/Cargo.toml crates/ton-connect-core/Cargo.toml
	cargo update --manifest-path bindgen/cpp/bindgen/Cargo.toml -p serde --precise 1.0.228
	cargo fetch --locked --manifest-path bindgen/cpp/bindgen/Cargo.toml --target "$_target"
	cd ..

	# Every Rust library goes into one archive, the way the tdesktop_rust stage
	# of upstream's Dockerfile builds it: each staticlib carries its own copy of
	# the Rust standard library, and two of them do not link together. The
	# manifest and lockfile come from desktop-app/patches, as upstream takes them.
	rm -rf tdesktop_rust
	mkdir -p tdesktop_rust/src
	cd tdesktop_rust
	printf 'pub use ::tlottie;\npub use ::wallet_engine;\npub use ::tinyasr;\npub use ::tinylid;\npub use ::tmath_c;\npub use ::tmarkdown_c;\n' > src/lib.rs
	cp "$srcdir/tdesktop_rust-$_patches_commit.Cargo.toml" Cargo.toml
	cp "$srcdir/tdesktop_rust-$_patches_commit.Cargo.lock" Cargo.lock
	# Keep the lockfile in sync with the wallet-engine serde pin above.
	cargo update -p serde --precise 1.0.228
	cargo fetch --locked --target "$_target"
	cd ..

	# abseil-cpp and libsrtp come from the system packages.
	cd tg_owt
	git rm -q src/third_party/{abseil-cpp,libsrtp}
	git submodule init
	git submodule set-url src/third_party/libyuv "$srcdir/libyuv"
	git submodule set-url src/third_party/sframe/src "$srcdir/sframe"
	git -c protocol.file.allow=always submodule update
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

	# Build tg_owt, upstream supports only the static library
	cmake -S tg_owt -B build_tg_owt \
		-G Ninja \
		-DCMAKE_BUILD_TYPE=None \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCMAKE_INSTALL_LIBDIR=lib \
		-DBUILD_SHARED_LIBS=OFF \
		-Wno-dev
	cmake --build build_tg_owt
	DESTDIR="$srcdir/deps" cmake --install build_tg_owt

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
		-Dtg_owt_DIR="$srcdir/deps/usr/lib/cmake/tg_owt" \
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
