# Maintainer: Revincx <revincx233@gmail.com>
# Based on Arch Linux's telegram-desktop 7.5.3-1:
# https://gitlab.archlinux.org/archlinux/packaging/packages/telegram-desktop/-/blob/main/PKGBUILD

pkgname=yurigram
pkgver=7.5.3
pkgrel=1
pkgdesc='Yet another unofficial tdesktop client'
arch=('x86_64' 'aarch64')
url="https://github.com/Revincx/Yurigram"
license=('GPL-3.0-or-later WITH OpenSSL-exception')
provides=('yurigram')
replaces=('yukigram-rua' 'yukigram-rua-bin')
conflicts=('yukigram-rua' 'yukigram-rua-bin')
depends=(
    'abseil-cpp'
    'cairo'
    'dav1d'
    'ffmpeg'
    'fontconfig'
    'glib2'
    'glibc'
    'hicolor-icon-theme'
    'hunspell'
    'kcoreaddons'
    'libavif'
    'libdispatch'
    'libdrm'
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
    'qrcodegencpp-cmake'
    'qt6-base'
    'qt6-declarative'
    'qt6-imageformats'
    'qt6-svg'
    'qt6-wayland'
    'rnnoise'
    'ttf-opensans'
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
    'python'
    'qt6-shadertools'
    'range-v3'
    'tl-expected'
    'vulkan-headers'
    'yasm'
)
optdepends=(
    'crow-translate: translation provider'
    'enchant: system spellcheck dictionaries support'
    'geoclue: geoinformation support'
    'webkit2gtk-4.1: embedded browser features (GTK 3)'
    'webkitgtk-6.0: embedded browser features (GTK 4)'
    'xdg-desktop-portal: desktop integration'
)

# Keep wallet-engine's LFS test snapshots as pointers for reproducible Git archives.
export GIT_LFS_SKIP_SMUDGE=1

_td_commit=d18edaa2992e9caf2968d44b5fb8bec52ebd1e66
_tg_owt_commit=b0f60203a4348eb4062346a18276170a499f9234
_libyuv_commit=1e2e3a35993609da1d89ac170b907719d555f4b3
_sframe_commit=6a37f061f4eda0c6594c91ecf99b5ff498c8c124
_tlottie_commit=92df98dc209bc39b1e567ec74a8c86a0af5239de
_wallet_engine_commit=e59e0d89d7ee90c388bf36e3334c5b276f396697
_tinyasr_commit=e034289132667fa8e87dd8d474a4dc59d447b2dc
_tinylid_commit=dc720ee2289ff0cbf5959a888294be1b928ac072
_tmath_commit=07d318749f99f6fb876d94191fb816595eb32eb3
_tmarkdown_commit=dd7cf4866be733acc1e22becc257143f4720c198
source=(
    "$pkgname::git+$url.git#tag=$pkgver-$pkgrel"
    "git+https://github.com/tdlib/td.git#commit=$_td_commit"
    "git+https://github.com/desktop-app/tg_owt.git#commit=$_tg_owt_commit"
    "git+https://gitlab.com/chromiumsrc/libyuv.git#commit=$_libyuv_commit"
    "git+https://github.com/cisco/sframe.git#commit=$_sframe_commit"
    "git+https://github.com/dkaraush/tlottie.git#commit=$_tlottie_commit"
    "git+https://github.com/i582/wallet-engine.git#commit=$_wallet_engine_commit"
    "git+https://github.com/dkaraush/tinyasr.git#commit=$_tinyasr_commit"
    "git+https://github.com/dkaraush/tinylid.git#commit=$_tinylid_commit"
    "git+https://github.com/desktop-app/tmath.git#commit=$_tmath_commit"
    "git+https://github.com/desktop-app/tmarkdown.git#commit=$_tmarkdown_commit"
    'tdesktop-rust.lib.rs'
)
sha512sums=(
    '2a7f61778db97d9b326ae779e7a10495b4cb8c23429b63cfc47e6f58284085d735ca118662eac644e9d47c1495feda9e3c6ea564290620e6c51856fdc14b02a9'
    'b224a8488ce904af4c9aa03384878811af2fb779aee2bd7daa76acbd3adfd5e0688340e4eea619f069c324397dc0422002526b2f9445c9f3bc0344c767fbbd54'
    'a46bb3e9fac3e07343bc32a4698a6204bf33e29f4f41d36e2fa5603a86a2f137f62fe6aa580c598ede7a13cf2e4d4b883d47ebea076c535a2448f53041078b4e'
    '4372202972c51fbfa27736e68980e538394dda422134596f5be8ef920a06ec312f7af6dbc3a1151bb7aff85c2921eab487d7c738887e06b3f9afbe46fdc65a15'
    'c639e075a43d99890d5f453b4b1bb7de912dc5a225349f412daecf1f2245646a3c8fd7ca489bc101d3ef1539bf21e9a25e1ac78340e51c7e979ae8ebd411df0a'
    'a7314f2d08e5a18e83f2d152f7b16f2279e8f43e5825b70f789cd3212d9455067251503dd18c9ae95a6a5ef764467a02aa1b177d196229ed4c9122669c0f95e1'
    '65bcdd86fa48896d4640f813c6e363b96310396ccb14db80539b4eefabe554c732e8771dec25a11b08382a4cd974d04d57e940c887d8e6497c9354edfe2e2f41'
    '412b129e16e9c3eea91d542fc10f8b448a5a733df8fc82f17a9e502dfdd7bd95c0a12dfa6fb1447aec31ff4b440ff0757bf9f01f0351279b2aeeb5ddf9de2be7'
    'd1470cce77a8c4d3260e0800b256b9f10a2195fe3804fcc3403e11b3abb6303c5c659104d15cbeebc1f2d91d496732af776f5374ed73b779db06110673f8648e'
    '2517312b5a11bd147b3f17e115cbd28568aed1a1e3575f528f23077b143f94afbabd093828ef9e60c7ad0232ad5961d38eefc32ab62cb81c5980d217194e1b2c'
    '2572fc73e83e1eabc0fa96d3784173898f93ee69fcb0c236e9d154b36b9d76c89eb56e0579e937efac3f60bb162f3ab279eae4e07833b5207b62f8a88a7a8567'
    'd495686b7993dbc3f92de5e0198d06d5248d987c4580f9814bb784a6593cd2ec1447e735472ed0ef80371a25f405ca4aa6fa8825721ffb89472fec704b1ad05b'
)

prepare() {
    local _patches="$srcdir/$pkgname/Telegram/ThirdParty/patches"

    git -C "$pkgname" submodule sync --recursive
    git -C "$pkgname" submodule update --init
    git -C "$pkgname/cmake" submodule update --init --recursive

    # Use system abseil-cpp and libsrtp, and only populate the two bundled submodules.
    git -C tg_owt -c protocol.file.allow=always \
        -c submodule.src/third_party/libyuv.url="$srcdir/libyuv" \
        -c submodule.src/third_party/sframe/src.url="$srcdir/sframe" \
        submodule update --init -- src/third_party/{libyuv,sframe/src}

    # Track new files so makepkg can restore a clean checkout on the next build.
    git -C wallet-engine apply --index "$_patches/wallet-engine.patch"
    install -Dm644 "$_patches"/tdesktop_rust/Cargo.{toml,lock} -t tdesktop_rust/
    install -Dm644 tdesktop-rust.lib.rs tdesktop_rust/src/lib.rs
    cargo fetch --locked --target host-tuple --manifest-path wallet-engine/bindgen/cpp/bindgen/Cargo.toml
    # The wallet bindings generator runs cargo metadata for all targets.
    cargo fetch --locked --manifest-path tdesktop_rust/Cargo.toml
    cargo fetch --locked --target host-tuple --manifest-path "$pkgname/Telegram/ThirdParty/twidget/rust/Cargo.toml"
}

bail() {
    echo "$@"
    exit 1
}

validate_api() {
    # Use the defaults from Telegram's snap/snapcraft.yaml.
    export API_ID=${API_ID:-"611335"}
    export API_HASH=${API_HASH:-"d524b414d21f4d37f08684c1df41ac9c"}

    [[ "$API_ID" =~ ^[1-9][0-9]*$ ]] || bail "API_ID must be a positive number"
    [[ "$API_HASH" =~ ^[0-9a-f]{32}$ ]] || bail "API_HASH must contain 32 hex digits [0-9a-f]"
}

_build_tdesktop_rust() {
    local _lib
    cd "$srcdir/tdesktop_rust"

    # Link the static archive into Yurigram and use the shared library for bindgen.
    CARGO_PROFILE_RELEASE_LTO=true CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1 \
        cargo rustc --frozen --lib --release --crate-type staticlib,cdylib --target-dir target
    install -Dm644 target/release/libtdesktop_rust.a -t install/lib/
    for _lib in tlottie tinyasr tinylid tmath tmarkdown; do
        install -Dm644 "../$_lib/include/$_lib.h" -t "install/include/$_lib/"
    done
    cp -r ../tmath/replay/. install/include/tmath/
    install -d install/include/wallet_engine
    cargo run --frozen --manifest-path ../wallet-engine/bindgen/cpp/bindgen/Cargo.toml -- \
        --library --out-dir install/include/wallet_engine target/release/libtdesktop_rust.so
}

_build_dependency() {
    local _dep="$srcdir/$1"
    shift
    cmake -S "$_dep" -B "$_dep/build" -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX="$_dep/install" \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DBUILD_SHARED_LIBS=OFF \
        -Wno-dev "$@"
    cmake --build "$_dep/build"
    cmake --install "$_dep/build"
}

build() {
    validate_api
    _build_tdesktop_rust
    _build_dependency td -DTD_E2E_ONLY=ON
    _build_dependency tg_owt

    cmake -S "$srcdir/$pkgname" -B "$srcdir/build" -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_LIBEXECDIR=lib \
        -Dtde2e_DIR="$srcdir/td/install/lib/cmake/tde2e" \
        -Dtg_owt_DIR="$srcdir/tg_owt/install/lib/cmake/tg_owt" \
        -DCMAKE_PREFIX_PATH="$srcdir/tdesktop_rust/install" \
        -DDESKTOP_APP_USE_PACKAGED_FONTS=ON \
        -DDESKTOP_APP_DISABLE_AUTOUPDATE=ON \
        -DTDESKTOP_API_ID="$API_ID" \
        -DTDESKTOP_API_HASH="$API_HASH"
    cmake --build "$srcdir/build"
}

package() {
    DESTDIR="$pkgdir" cmake --install "$srcdir/build"
}
