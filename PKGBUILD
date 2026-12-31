pkgname=nagram-desktop
pkgver=7.5.2.2
# Pinned commits can be found in snap/snapcraft.yaml:
# https://github.com/telegramdesktop/tdesktop/blob/dev/snap/snapcraft.yaml
_td_commit=d18edaa2992e9caf2968d44b5fb8bec52ebd1e66
_tg_owt_commit=3c0cd50d09e268004a9b83702692760da415e3e4
_tlottie_commit=92df98dc209bc39b1e567ec74a8c86a0af5239de
_wallet_engine_commit=e59e0d89d7ee90c388bf36e3334c5b276f396697
_tinyasr_commit=e034289132667fa8e87dd8d474a4dc59d447b2dc
_tinylid_commit=dc720ee2289ff0cbf5959a888294be1b928ac072
_tmath_commit=07d318749f99f6fb876d94191fb816595eb32eb3
_tmarkdown_commit=dd7cf4866be733acc1e22becc257143f4720c198
pkgrel=2
pkgdesc='An independent Telegram client built with Qt.'
arch=('x86_64')
url="https://github.com/NextAlone/Nagram-Qt"
license=('GPL-3.0-or-later WITH OpenSSL-exception')
depends=(
  'abseil-cpp'
  'ffmpeg'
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
  'webkit2gtk-4.1: embedded browser features provided by webkit2gtk-4.1 (gtk3)'
  'webkitgtk-6.0: embedded browser features provided by webkitgtk-6.0 (gtk4)'
  'xdg-desktop-portal: desktop integration'
)
source=(
  "git+https://github.com/NextAlone/Nagram-Qt.git#tag=v${pkgver}"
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
  # Crate entry point from the tdesktop_rust part in snap/snapcraft.yaml
  "tdesktop-rust.lib.rs"

  "git+https://github.com/Microsoft/GSL.git"
  "git+https://github.com/Cyan4973/xxHash.git"
  "git+https://github.com/lz4/lz4.git"
  "git+https://github.com/desktop-app/lib_crl.git"
  "git+https://github.com/desktop-app/lib_rpl.git"
  "git+https://github.com/desktop-app/lib_base.git"
  "git+https://github.com/desktop-app/codegen.git"
  "git+https://github.com/desktop-app/lib_ui.git"
  "git+https://github.com/desktop-app/lib_lottie.git"
  "git+https://github.com/desktop-app/lib_tl.git"
  "git+https://github.com/desktop-app/lib_spellcheck.git"
  "git+https://github.com/desktop-app/lib_storage.git"
  "git+https://github.com/desktop-app/cmake_helpers.git"
  "git+https://github.com/TartanLlama/expected.git"
  "git+https://github.com/nayuki/QR-Code-generator.git"
  "git+https://github.com/desktop-app/lib_qr.git"
  "git+https://github.com/hunspell/hunspell.git"
  "git+https://github.com/ericniebler/range-v3.git"
  "git+https://github.com/hamonikr/nimf.git"
  "git+https://github.com/hime-ime/hime.git"
  "git+https://github.com/fcitx/fcitx5-qt.git"
  "git+https://github.com/desktop-app/lib_webrtc.git"
  "git+https://github.com/TelegramMessenger/tgcalls.git"
  "git+https://github.com/desktop-app/lib_webview.git"
  "git+https://github.com/KDE/kimageformats.git"
  "git+https://github.com/KDE/kcoreaddons.git"
  "git+https://github.com/google/cld3.git"
  "git+https://github.com/desktop-app/libprisma.git"
  "git+https://github.com/flatpak/xdg-desktop-portal.git"
  "git+https://github.com/desktop-app/lib_translate.git"
  "git+https://github.com/tzcnt/TooManyCooks.git"
  "git+https://github.com/PJK/libcbor.git"
  "git+https://github.com/Yubico/libfido2.git"
  "git+https://github.com/tsyrogit/zxcvbn-c.git"
  "git+https://github.com/TelegramMessenger/twidget.git"
  "git+https://github.com/TelegramMessenger/widget-sandbox.git"
  "git+https://gitlab.com/mnauw/cppgir.git"
  "git+https://github.com/martinmoene/expected-lite.git"
  "git+https://github.com/TelegramMessenger/quickjs.git"
  "git+https://github.com/TelegramMessenger/nova-safe.git"
  "git+https://github.com/desktop-app/patches.git"
)
sha512sums=('c091f50fb221669be0372c8f73b7f7cb847d98a493bd63a7f5473f2d53e9ddcca399350d7daddf6023b8f3e2f1f1e7d90ff05f73d4e6797768dca39236bb1db4'
            'b224a8488ce904af4c9aa03384878811af2fb779aee2bd7daa76acbd3adfd5e0688340e4eea619f069c324397dc0422002526b2f9445c9f3bc0344c767fbbd54'
            'fd557b4b0d617c7a63ef036c05a024357792ae48ac0d9706876c2f348d570f5016d609593e073ee64f371295957bcd0f83d2013f139dd7d2605e075cc0e23847'
            'SKIP'
            'SKIP'
            'a7314f2d08e5a18e83f2d152f7b16f2279e8f43e5825b70f789cd3212d9455067251503dd18c9ae95a6a5ef764467a02aa1b177d196229ed4c9122669c0f95e1'
            '65bcdd86fa48896d4640f813c6e363b96310396ccb14db80539b4eefabe554c732e8771dec25a11b08382a4cd974d04d57e940c887d8e6497c9354edfe2e2f41'
            '412b129e16e9c3eea91d542fc10f8b448a5a733df8fc82f17a9e502dfdd7bd95c0a12dfa6fb1447aec31ff4b440ff0757bf9f01f0351279b2aeeb5ddf9de2be7'
            'd1470cce77a8c4d3260e0800b256b9f10a2195fe3804fcc3403e11b3abb6303c5c659104d15cbeebc1f2d91d496732af776f5374ed73b779db06110673f8648e'
            '2517312b5a11bd147b3f17e115cbd28568aed1a1e3575f528f23077b143f94afbabd093828ef9e60c7ad0232ad5961d38eefc32ab62cb81c5980d217194e1b2c'
            '2572fc73e83e1eabc0fa96d3784173898f93ee69fcb0c236e9d154b36b9d76c89eb56e0579e937efac3f60bb162f3ab279eae4e07833b5207b62f8a88a7a8567'
            'd495686b7993dbc3f92de5e0198d06d5248d987c4580f9814bb784a6593cd2ec1447e735472ed0ef80371a25f405ca4aa6fa8825721ffb89472fec704b1ad05b'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP')

prepare() {
  git -C Nagram-Qt submodule init
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/GSL".url "file://${srcdir}/GSL"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/xxHash".url "file://${srcdir}/xxHash"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/lz4".url "file://${srcdir}/lz4"
  git -C Nagram-Qt config --local submodule."Telegram/lib_crl".url "file://${srcdir}/lib_crl"
  git -C Nagram-Qt config --local submodule."Telegram/lib_rpl".url "file://${srcdir}/lib_rpl"
  git -C Nagram-Qt config --local submodule."Telegram/lib_base".url "file://${srcdir}/lib_base"
  git -C Nagram-Qt config --local submodule."Telegram/codegen".url "file://${srcdir}/codegen"
  git -C Nagram-Qt config --local submodule."Telegram/lib_ui".url "file://${srcdir}/lib_ui"
  git -C Nagram-Qt config --local submodule."Telegram/lib_lottie".url "file://${srcdir}/lib_lottie"
  git -C Nagram-Qt config --local submodule."Telegram/lib_tl".url "file://${srcdir}/lib_tl"
  git -C Nagram-Qt config --local submodule."Telegram/lib_spellcheck".url "file://${srcdir}/lib_spellcheck"
  git -C Nagram-Qt config --local submodule."Telegram/lib_storage".url "file://${srcdir}/lib_storage"
  git -C Nagram-Qt config --local submodule."cmake".url "file://${srcdir}/cmake_helpers"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/expected".url "file://${srcdir}/expected"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/QR".url "file://${srcdir}/QR-Code-generator"
  git -C Nagram-Qt config --local submodule."Telegram/lib_qr".url "file://${srcdir}/lib_qr"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/hunspell".url "file://${srcdir}/hunspell"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/range-v3".url "file://${srcdir}/range-v3"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/nimf".url "file://${srcdir}/nimf"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/fcitx5-qt".url "file://${srcdir}/fcitx5-qt"
  git -C Nagram-Qt config --local submodule."Telegram/lib_webrtc".url "file://${srcdir}/lib_webrtc"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/tgcalls".url "file://${srcdir}/tgcalls"
  git -C Nagram-Qt config --local submodule."Telegram/lib_webview".url "file://${srcdir}/lib_webview"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/kimageformats".url "file://${srcdir}/kimageformats"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/kcoreaddons".url "file://${srcdir}/kcoreaddons"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/cld3".url "file://${srcdir}/cld3"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/libprisma".url "file://${srcdir}/libprisma"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/xdg-desktop-portal".url "file://${srcdir}/xdg-desktop-portal"
  git -C Nagram-Qt config --local submodule."Telegram/lib_translate".url "file://${srcdir}/lib_translate"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/TooManyCooks".url "file://${srcdir}/TooManyCooks"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/libcbor".url "file://${srcdir}/libcbor"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/libfido2".url "file://${srcdir}/libfido2"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/zxcvbn".url "file://${srcdir}/zxcvbn-c"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/twidget".url "file://${srcdir}/twidget"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/widget-sandbox".url "file://${srcdir}/widget-sandbox"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/nova-safe".url "file://${srcdir}/nova-safe"
  git -C Nagram-Qt config --local submodule."Telegram/ThirdParty/patches".url "file://${srcdir}/patches"
  git -C Nagram-Qt -c protocol.file.allow=always submodule update

  git -C Nagram-Qt/cmake submodule init
  git -C Nagram-Qt/cmake config --local submodule."external/glib/cppgir".url "file://${srcdir}/cppgir"
  git -C Nagram-Qt/cmake -c protocol.file.allow=always submodule update

  git -C Nagram-Qt/cmake/external/glib/cppgir submodule init
  git -C Nagram-Qt/cmake/external/glib/cppgir config --local submodule."expected-lite".url "file://${srcdir}/expected-lite" 
  git -C Nagram-Qt/cmake/external/glib/cppgir -c protocol.file.allow=always submodule update

  git -C Nagram-Qt/Telegram/ThirdParty/widget-sandbox submodule init
  git -C Nagram-Qt/Telegram/ThirdParty/widget-sandbox config --local submodule."packages/ios/Sources/CQuickJS/quickjs".url "file://${srcdir}/quickjs"
  git -C Nagram-Qt/Telegram/ThirdParty/widget-sandbox -c protocol.file.allow=always submodule update

  git -C tg_owt rm src/third_party/{abseil-cpp,libsrtp}
  git -C tg_owt submodule init
  git -C tg_owt config --local submodule."src/third_party/libyuv".url "file://${srcdir}/libyuv"
  git -C tg_owt config --local submodule."src/third_party/sframe/src".url "file://${srcdir}/sframe"
  git -C tg_owt -c protocol.file.allow=always submodule update

  local _patches="$srcdir/Nagram-Qt/Telegram/ThirdParty/patches"

  # Telegram's wallet bindings depend on the patched wallet-engine API.
  patch -d "$srcdir/wallet-engine" -Np1 -i "$_patches/wallet-engine.patch"
  cargo fetch --locked --manifest-path "$srcdir/wallet-engine/bindgen/cpp/bindgen/Cargo.toml" --target host-tuple

  install -Dm644 "$_patches"/tdesktop_rust/Cargo.{toml,lock} -t tdesktop_rust/
  install -Dm644 tdesktop-rust.lib.rs tdesktop_rust/src/lib.rs

  cd "$srcdir/tdesktop_rust"
  cargo fetch --locked --target host-tuple
}

build() {
  # Build unified tdesktop_rust archive
  # Refer to upstream's tdesktop_rust part in snap/snapcraft.yaml
  cd tdesktop_rust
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
  cd ..

  # Build td
  cmake -S td -B td/build \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX="$PWD/td/install" \
    -Wno-dev \
    -DTD_E2E_ONLY=ON
  cmake --build td/build
  cmake --install td/build

  # Build tg_owt
  # Upstream stated that only static builds are really supported so that's what we'll do.
  # https://github.com/desktop-app/tg_owt/issues/75#issuecomment-992061171
  cmake -S "$srcdir/tg_owt" -B "$srcdir/tg_owt/build" -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX="$srcdir/tg_owt/install" \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DBUILD_SHARED_LIBS=OFF
  cmake --build "$srcdir/tg_owt/build"
  cmake --install "$srcdir/tg_owt/build"

  if [[ -n "${MAKEPKG_NAGRAM_DESKTOP_API_ID}" ]] && [[ -n "${MAKEPKG_NAGRAM_DESKTOP_API_HASH}" ]]
  then
  	_api_defines=(-DTDESKTOP_API_ID="${MAKEPKG_NAGRAM_DESKTOP_API_ID}"
                  -DTDESKTOP_API_HASH="${MAKEPKG_NAGRAM_DESKTOP_API_HASH}")
  else
  	_api_defines=(-DTDESKTOP_API_TEST=ON)
  fi

  cmake -B build -S Nagram-Qt -G Ninja \
    -DCMAKE_INSTALL_PREFIX="/usr" \
    -DCMAKE_INSTALL_LIBEXECDIR=lib \
    -Dtde2e_DIR="$PWD/td/install/lib/cmake/tde2e" \
    -Dtg_owt_DIR="$srcdir/tg_owt/install/lib/cmake/tg_owt" \
    -DCMAKE_PREFIX_PATH="$PWD/tdesktop_rust/install" \
    -DCMAKE_BUILD_TYPE=None \
    -DDESKTOP_APP_USE_PACKAGED_FONTS=ON \
    "${_api_defines[@]}"
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}

