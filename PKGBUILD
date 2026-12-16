# Maintainer: Timothy Redaelli <timothy@fsfe.org>

# Based on telegram-desktop PKGBUILD
# Contributor: Sven-Hendrik Haase <svenstaro@archlinux.org>
# Contributor: hexchain <i@hexchain.org>

pkgname=mercurygram-desktop
pkgver=7.5.3.1
# tde2e, tg_owt and Rust crate pins from snap/snapcraft.yaml at the v${pkgver} tag.
_td_commit=51743dfd01dff6179e2d8f7095729caa4e2222e9
_tg_owt_commit=b0f60203a4348eb4062346a18276170a499f9234
_tlottie_commit=92df98dc209bc39b1e567ec74a8c86a0af5239de
_wallet_engine_commit=e59e0d89d7ee90c388bf36e3334c5b276f396697
_tinyasr_commit=e034289132667fa8e87dd8d474a4dc59d447b2dc
_tinylid_commit=dc720ee2289ff0cbf5959a888294be1b928ac072
_tmath_commit=07d318749f99f6fb876d94191fb816595eb32eb3
_tmarkdown_commit=dd7cf4866be733acc1e22becc257143f4720c198
pkgrel=2
pkgdesc='Privacy-focused Telegram Desktop fork'
arch=('x86_64')
url="https://mercurygram.org/"
license=('GPL-3.0-or-later WITH OpenSSL-exception')
depends=(
  'abseil-cpp'
  'ada'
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
  'libfido2'
  'libgcc'
  'libheif'
  'libjpeg-turbo'
  'libjxl'
  'libdrm' # libdrm is dynamically loaded via dlopen by tg_owt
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
  'qt6-base'
  'qt6-declarative'
  'qt6-imageformats'
  'qt6-svg'
  'qt6-wayland'
  'qt6-webchannel'
  'qt6-webengine'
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
  'qt6-shadertools'
  'gperf'
  'libepoxy'
  'libva'
  'microsoft-gsl'
  'ninja'
  'python'
  'range-v3'
  'tl-expected'
  'vulkan-headers'
  'yasm'
)
optdepends=(
  'geoclue: geoinformation support'
  'crow-translate: translation provider'
  'xdg-desktop-portal: desktop integration'
)
source=(
  "https://github.com/Mercurygram/mdesktop/releases/download/v${pkgver}/Mercurygram-${pkgver}-source-full.tar.gz"
  "git+https://github.com/tdlib/td.git#commit=${_td_commit}"
  # tg_owt and its submodules
  "git+https://github.com/desktop-app/tg_owt.git#commit=${_tg_owt_commit}"
  "git+https://gitlab.com/chromiumsrc/libyuv.git"
  "git+https://github.com/cisco/sframe.git"
  # Upstream combines all Rust dependencies into a single static archive
  "git+https://github.com/dkaraush/tlottie.git#commit=${_tlottie_commit}"
  "git+https://github.com/i582/wallet-engine.git#commit=${_wallet_engine_commit}"
  "git+https://github.com/dkaraush/tinyasr.git#commit=${_tinyasr_commit}"
  "git+https://github.com/dkaraush/tinylid.git#commit=${_tinylid_commit}"
  "git+https://github.com/desktop-app/tmath.git#commit=${_tmath_commit}"
  "git+https://github.com/desktop-app/tmarkdown.git#commit=${_tmarkdown_commit}"
)
sha512sums=('0dbcd847620d32bb1449e8513b115191bac7753966a570199f0cb92c8843b4119be5e40e8e2556e1c9f8f3af0d40b85a63e6820567e18c3d8986e5d92b7946d6'
            'd622b8f3580ee49415546d025c4ba45f5b2de50b315fc379dc57c0427c5f815c7cc3820cca937c12182ee461641bb61f87ebc99b6c74a1a666cea9a08f0f41a0'
            'a46bb3e9fac3e07343bc32a4698a6204bf33e29f4f41d36e2fa5603a86a2f137f62fe6aa580c598ede7a13cf2e4d4b883d47ebea076c535a2448f53041078b4e'
            'SKIP'
            'SKIP'
            'a7314f2d08e5a18e83f2d152f7b16f2279e8f43e5825b70f789cd3212d9455067251503dd18c9ae95a6a5ef764467a02aa1b177d196229ed4c9122669c0f95e1'
            '65bcdd86fa48896d4640f813c6e363b96310396ccb14db80539b4eefabe554c732e8771dec25a11b08382a4cd974d04d57e940c887d8e6497c9354edfe2e2f41'
            '412b129e16e9c3eea91d542fc10f8b448a5a733df8fc82f17a9e502dfdd7bd95c0a12dfa6fb1447aec31ff4b440ff0757bf9f01f0351279b2aeeb5ddf9de2be7'
            'd1470cce77a8c4d3260e0800b256b9f10a2195fe3804fcc3403e11b3abb6303c5c659104d15cbeebc1f2d91d496732af776f5374ed73b779db06110673f8648e'
            '2517312b5a11bd147b3f17e115cbd28568aed1a1e3575f528f23077b143f94afbabd093828ef9e60c7ad0232ad5961d38eefc32ab62cb81c5980d217194e1b2c'
            '2572fc73e83e1eabc0fa96d3784173898f93ee69fcb0c236e9d154b36b9d76c89eb56e0579e937efac3f60bb162f3ab279eae4e07833b5207b62f8a88a7a8567')

prepare() {
  local _patches="$srcdir/tdesktop-$pkgver-full/Telegram/ThirdParty/patches"

  # Install the widget helper in its own libexec folder, upstream reuses
  # telegram-desktop's /usr/lib/TelegramDesktop and conflicts with it
  sed -i 's|/TelegramDesktop"|/MercurygramDesktop"|' \
    "$srcdir/tdesktop-$pkgver-full/Telegram/cmake/telegram_widget_helper.cmake"

  cd "$srcdir/tg_owt"
  git rm src/third_party/{abseil-cpp,libsrtp}

  git submodule init
  git submodule set-url src/third_party/libyuv "$srcdir/libyuv"
  git submodule set-url src/third_party/sframe/src "$srcdir/sframe"
  git -c protocol.file.allow=always submodule update

  # tdesktop's wallet bindings depend on the patched wallet-engine API
  patch -d "$srcdir/wallet-engine" -Np1 -i "$_patches/wallet-engine.patch"
  cargo fetch --locked --manifest-path "$srcdir/wallet-engine/bindgen/cpp/bindgen/Cargo.toml" --target host-tuple

  # Crate entry point from the tdesktop_rust part in snap/snapcraft.yaml
  install -Dm644 "$_patches"/tdesktop_rust/Cargo.{toml,lock} -t "$srcdir/tdesktop_rust/"
  install -d "$srcdir/tdesktop_rust/src"
  printf 'pub use ::%s;\n' tlottie wallet_engine tinyasr tinylid tmath_c tmarkdown_c \
    > "$srcdir/tdesktop_rust/src/lib.rs"

  cd "$srcdir/tdesktop_rust"
  cargo fetch --locked --target host-tuple
}

_build_tdesktop_rust() {
  cd "$srcdir/tdesktop_rust"
  export CARGO_PROFILE_RELEASE_LTO=true
  export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
  cargo rustc --frozen --lib --release --crate-type staticlib,cdylib
  install -Dm644 target/release/libtdesktop_rust.a -t install/lib/
  install -Dm644 ../tlottie/include/tlottie.h -t install/include/tlottie/
  install -Dm644 ../tinyasr/include/tinyasr.h -t install/include/tinyasr/
  install -Dm644 ../tinylid/include/tinylid.h -t install/include/tinylid/
  install -Dm644 ../tmath/include/tmath.h -t install/include/tmath/
  cp -r ../tmath/replay/. install/include/tmath/
  install -Dm644 ../tmarkdown/include/tmarkdown.h -t install/include/tmarkdown/
  install -d install/include/wallet_engine
  cargo run --frozen --manifest-path ../wallet-engine/bindgen/cpp/bindgen/Cargo.toml -- \
    --library --out-dir install/include/wallet_engine \
    target/release/libtdesktop_rust.so
}

_build_td() {
  cmake -S "$srcdir/td" -B "$srcdir/td/build" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX="$srcdir/td/install" \
    -Wno-dev \
    -DTD_E2E_ONLY=ON
  cmake --build "$srcdir/td/build"
  cmake --install "$srcdir/td/build"
}

_build_tg_owt() {
  # Upstream stated that only static builds are really supported.
  # https://github.com/desktop-app/tg_owt/issues/75#issuecomment-992061171
  cmake -S "$srcdir/tg_owt" -B "$srcdir/tg_owt/build" -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX="$srcdir/tg_owt/install" \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DBUILD_SHARED_LIBS=OFF
  cmake --build "$srcdir/tg_owt/build"
  cmake --install "$srcdir/tg_owt/build"
}

build() {
  _build_tdesktop_rust
  _build_td
  _build_tg_owt

  cmake -B "$srcdir/build" -S "$srcdir/tdesktop-$pkgver-full" -G Ninja \
    -DCMAKE_VERBOSE_MAKEFILE=ON \
    -DCMAKE_INSTALL_PREFIX="/usr" \
    -DCMAKE_INSTALL_LIBEXECDIR=lib \
    -Dtde2e_DIR="$srcdir/td/install/lib/cmake/tde2e" \
    -Dtg_owt_DIR="$srcdir/tg_owt/install/lib/cmake/tg_owt" \
    -DCMAKE_PREFIX_PATH="$srcdir/tdesktop_rust/install" \
    -DCMAKE_BUILD_TYPE=None \
    -DDESKTOP_APP_USE_QTWEBENGINE=ON \
    -DTDESKTOP_API_ID=575730 \
    -DTDESKTOP_API_HASH=723c7927097f8487d229438af766e329
  cmake --build "$srcdir/build"
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
