# Maintainer: Alesar1
# Contributor: solopasha <daron439 at gmail dot com>
# Contributor: KspLite <ksplite@outlook.com>
# Contributor: Daniil Kovalev <daniil@kovalev.website>
pkgname=0wgram
pkgver=1.4.5
pkgrel=1
epoch=1
pkgdesc='Unofficial desktop version of Telegram messaging app'
arch=('x86_64' 'aarch64')
url="https://github.com/clansty/tdesktop"
license=('GPL3')
depends=(
  'abseil-cpp'
  'cairo'
  'ffmpeg'
  'fontconfig'
  'glib2'
  'glibc'
  'hicolor-icon-theme'
  'hunspell'
  'kcoreaddons'
  'libavif'
  'libcbor'
  'libdispatch'
  'libfido2'
  'libgcc'
  'libheif'
  'libjxl'
  'libsrtp'
  'libstdc++'
  'libxcomposite'
  'libxdamage'
  'libxrandr'
  'libxtst'
  'lz4'
  'minizip'
  'openal'
  'openh264'
  'openssl'
  'pango'
  'pipewire'
  'protobuf'
  'qt6-imageformats'
  'qt6-svg'
  'qt6-wayland'
  'rnnoise'
  'xxhash'
  'zlib'
  'zstd'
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
  'python'
  'range-v3'
  'tl-expected'
)
optdepends=(
  'geoclue: geoinformation support'
  'crow-translate: translation provider'
  'webkit2gtk-4.1: embedded browser features provided by webkit2gtk-4.1'
  'webkitgtk-6.0: embedded browser features provided by webkitgtk-6.0 (Wayland only)'
  'xdg-desktop-portal: desktop integration'
)

_td_commit=51743dfd01dff6179e2d8f7095729caa4e2222e9
commit="ff5740a79c"
source=("git+${url}.git#commit=${commit}"
  "git+https://github.com/tdlib/td.git#commit=${_td_commit}"
  "tdesktop-patches::git+https://github.com/desktop-app/patches.git#commit=cb0462cbe5e54f7db94d91a5986ecd32ce65943b"
  "tlottie::git+https://github.com/dkaraush/tlottie.git#commit=92df98dc209bc39b1e567ec74a8c86a0af5239de"
  "wallet-engine::git+https://github.com/i582/wallet-engine.git#commit=e59e0d89d7ee90c388bf36e3334c5b276f396697"
  "tinyasr::git+https://github.com/dkaraush/tinyasr.git#commit=e034289132667fa8e87dd8d474a4dc59d447b2dc"
  "tinylid::git+https://github.com/dkaraush/tinylid.git#commit=dc720ee2289ff0cbf5959a888294be1b928ac072"
  "tmath::git+https://github.com/desktop-app/tmath.git#commit=07d318749f99f6fb876d94191fb816595eb32eb3"
  "tmarkdown::git+https://github.com/desktop-app/tmarkdown.git#commit=dd7cf4866be733acc1e22becc257143f4720c198")

sha512sums=('SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP')

prepare() {
    cd "$srcdir/tdesktop"
    git submodule sync --recursive
    git submodule update --init --recursive

    if ! git -C "$srcdir/wallet-engine" apply --reverse --check "$srcdir/tdesktop-patches/wallet-engine.patch" 2>/dev/null; then
        git -C "$srcdir/wallet-engine" apply "$srcdir/tdesktop-patches/wallet-engine.patch"
    fi
    sed -i 's/"=1\.0\.229"/"1.0"/g; s/"1\.0\.229"/"1.0"/g' \
        "$srcdir/wallet-engine/Cargo.toml" \
        "$srcdir/wallet-engine/crates/ton-connect-core/Cargo.toml" \
        "$srcdir/wallet-engine/crates/ton-connect-client/Cargo.toml"
}

build() {
    cmake -S "$srcdir/td" -B "$srcdir/td/build" -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX="$srcdir/td/install" \
        -Wno-dev \
        -DTD_E2E_ONLY=ON
    cmake --build "$srcdir/td/build"
    cmake --install "$srcdir/td/build"

    local rust_build="$srcdir/tdesktop_rust_build"
    local rust_prefix="$srcdir/tdesktop_rust_prefix"
    rm -rf "$rust_build" "$rust_prefix"
    mkdir -p "$rust_build" "$rust_prefix/lib" \
        "$rust_prefix/include/tlottie" \
        "$rust_prefix/include/wallet_engine" \
        "$rust_prefix/include/tinyasr" \
        "$rust_prefix/include/tinylid" \
        "$rust_prefix/include/tmath" \
        "$rust_prefix/include/tmarkdown"

    pushd "$rust_build" >/dev/null
    cargo new --lib --vcs none tdesktop_rust
    cd tdesktop_rust
    printf 'pub use ::tlottie;\npub use ::wallet_engine;\npub use ::tinyasr;\npub use ::tinylid;\npub use ::tmath_c;\npub use ::tmarkdown_c;\n' > src/lib.rs
    cargo add --path "$srcdir/tlottie" --features c-api
    cargo add --path "$srcdir/wallet-engine"
    cargo add --path "$srcdir/tinyasr" --features c-api
    cargo add --path "$srcdir/tinylid" --features c-api
    cargo add --path "$srcdir/tmath/ffi"
    cargo add --path "$srcdir/tmarkdown/ffi"
    cargo rustc --lib --release \
        --crate-type staticlib --crate-type cdylib \
        -- --print native-static-libs

    cp target/release/libtdesktop_rust.a "$rust_prefix/lib/libtdesktop_rust.a"
    cp "$srcdir/tlottie/include/tlottie.h" "$rust_prefix/include/tlottie/tlottie.h"
    cp "$srcdir/tinyasr/include/tinyasr.h" "$rust_prefix/include/tinyasr/tinyasr.h"
    cp "$srcdir/tinylid/include/tinylid.h" "$rust_prefix/include/tinylid/tinylid.h"
    cp "$srcdir/tmath/include/tmath.h" "$rust_prefix/include/tmath/"
    cp -R "$srcdir/tmath/replay/." "$rust_prefix/include/tmath/"
    cp "$srcdir/tmarkdown/include/tmarkdown.h" "$rust_prefix/include/tmarkdown/"
    cargo run --manifest-path "$srcdir/wallet-engine/bindgen/cpp/bindgen/Cargo.toml" --locked -- \
        --library --out-dir "$rust_prefix/include/wallet_engine" \
        target/release/libtdesktop_rust.so
    popd >/dev/null

    cmake -B build -S tdesktop -G Ninja \
        -DCMAKE_VERBOSE_MAKEFILE=ON \
        -DCMAKE_INSTALL_PREFIX="/usr" \
        -DCMAKE_INSTALL_LIBEXECDIR="lib/0wgram" \
        -Dtde2e_DIR="$srcdir/td/install/lib/cmake/tde2e" \
        -DCMAKE_PREFIX_PATH="$rust_prefix" \
        -DCMAKE_BUILD_TYPE=Release \
        -DDESKTOP_APP_DISABLE_AUTOUPDATE=ON \
        -DDESKTOP_APP_DISABLE_CRASH_REPORTS=ON \
        -DTDESKTOP_API_ID=611335 \
        -DTDESKTOP_API_HASH=d524b414d21f4d37f08684c1df41ac9c
    cmake --build build --target Telegram
}

_pkgname_original=org.telegram.desktop
_pkgname_new=com.clansty.0wgram

package() {
    DESTDIR="$pkgdir" cmake --install build
    mv "$pkgdir/usr/bin/Telegram" "$pkgdir/usr/bin/${pkgname}"
    find "$pkgdir" -type f -name "${_pkgname_original}.png" -exec rename ${_pkgname_original}.png ${_pkgname_new}.png {} \;
    mv "$pkgdir/usr/share/icons/hicolor/symbolic/apps/${_pkgname_original}-symbolic.svg" "$pkgdir/usr/share/icons/hicolor/symbolic/apps/${_pkgname_new}-symbolic.svg"
    mv "$pkgdir/usr/share/icons/hicolor/symbolic/apps/${_pkgname_original}-mute-symbolic.svg" "$pkgdir/usr/share/icons/hicolor/symbolic/apps/${_pkgname_new}-mute-symbolic.svg"
    mv "$pkgdir/usr/share/icons/hicolor/symbolic/apps/${_pkgname_original}-attention-symbolic.svg" "$pkgdir/usr/share/icons/hicolor/symbolic/apps/${_pkgname_new}-attention-symbolic.svg"
}
