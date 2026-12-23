##Copied from official telegram-desktop PKGBUILD.
##If you spot any issues, please don't hesitate to email me.
##Email: pony at just-a-pony dot net
pkgname=yukigram-desktop-clang
pkgver=7.5.4.0

#they must gone mad
_td_commit=d18edaa2992e9caf2968d44b5fb8bec52ebd1e66
_tg_owt_commit=b0f60203a4348eb4062346a18276170a499f9234
_tlottie_commit=92df98dc209bc39b1e567ec74a8c86a0af5239de
_wallet_engine_commit=e59e0d89d7ee90c388bf36e3334c5b276f396697
_tinyasr_commit=bd8e59900de75a18ce1dc0041d6afb703a53c117
_tinylid_commit=dc720ee2289ff0cbf5959a888294be1b928ac072
_tmath_commit=07d318749f99f6fb876d94191fb816595eb32eb3
_tmarkdown_commit=dd7cf4866be733acc1e22becc257143f4720c198

pkgrel=1
pkgdesc='yukigram-desktop,build much faster&less memory requirment with clang'
arch=('x86_64')
url="https://github.com/yukigram/yukigram"
license=('GPL-3.0-or-later WITH OpenSSL-exception')

provides=(yukigram-desktop)
conflicts=(yukigram-desktop)

options=(!lto !debug !ccache strip)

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
  'cargo'
  'clang'
  'cmake'
  'git'
  'glib2-devel'
  'gobject-introspection'
  'gperf'
  'libepoxy'
  'libva'
  'llvm'
  'microsoft-gsl'
  'mold'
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
  'geoclue: geoinformation support'
  'enchant: system spellcheck dictionaries support'
  'crow-translate: translation provider'
  'webkit2gtk-4.1: embedded browser features provided by webkit2gtk-4.1 (gtk3)'
  'webkitgtk-6.0: embedded browser features provided by webkitgtk-6.0 (gtk4)'
  'xdg-desktop-portal: desktop integration'
)

source=(
  "https://github.com/telegramdesktop/tdesktop/releases/download/v${pkgver%.*}/tdesktop-${pkgver%.*}-full.tar.gz"
  "git+https://github.com/tdlib/td.git#commit=${_td_commit}"
  "https://github.com/yukigram/yukigram/archive/refs/tags/v${pkgver}.tar.gz"
  "0000-Fix-Pony-fix-lang-res-file-loc.patch"
  "git+https://github.com/desktop-app/tg_owt.git#commit=${_tg_owt_commit}"
  "git+https://gitlab.com/chromiumsrc/libyuv.git"
  "git+https://github.com/cisco/sframe.git"
  "git+https://github.com/dkaraush/tlottie.git#commit=${_tlottie_commit}"
  "git+https://github.com/i582/wallet-engine.git#commit=${_wallet_engine_commit}"
  "git+https://github.com/dkaraush/tinyasr.git#commit=${_tinyasr_commit}"
  "git+https://github.com/dkaraush/tinylid.git#commit=${_tinylid_commit}"
  "git+https://github.com/desktop-app/tmath.git#commit=${_tmath_commit}"
  "git+https://github.com/desktop-app/tmarkdown.git#commit=${_tmarkdown_commit}"
  "tdesktop-rust.lib.rs"
)

sha512sums=('41befaf4f4edbc3130387837f327fd2b95ddae4e9eb7a62cb6c256779c46506a0cff9189af63607a9728d7142d68111122a3062e59bf03f458198779e934f44e'
            'b224a8488ce904af4c9aa03384878811af2fb779aee2bd7daa76acbd3adfd5e0688340e4eea619f069c324397dc0422002526b2f9445c9f3bc0344c767fbbd54'
            '779dba447876888724c15fb97aba52abdc461576625f867732dc61168b41ff2ba2bcc54281e9383511ff4bbbfbb39fedf35f0d1233be594d0c361ce506ed63ae'
            '392c4ca2a7b6dc276a49f5281949ec4f96707c881113441c1c717e5fd6cc689a85634a49bbd6f55150d09340be298cb25bf2b5d54b1a2fe87b5baa87f1c0ea72'
            'a46bb3e9fac3e07343bc32a4698a6204bf33e29f4f41d36e2fa5603a86a2f137f62fe6aa580c598ede7a13cf2e4d4b883d47ebea076c535a2448f53041078b4e'
            'SKIP'
            'SKIP'
            'a7314f2d08e5a18e83f2d152f7b16f2279e8f43e5825b70f789cd3212d9455067251503dd18c9ae95a6a5ef764467a02aa1b177d196229ed4c9122669c0f95e1'
            '65bcdd86fa48896d4640f813c6e363b96310396ccb14db80539b4eefabe554c732e8771dec25a11b08382a4cd974d04d57e940c887d8e6497c9354edfe2e2f41'
            '953299d85152a59e2f95dc86cb37f4140f79baee3ad04ae676ae01fd23ea970c6ae10a0cbb6427748cf47e2ef98a6dfa53f74955118fe17261d1f7903582be73'
            'd1470cce77a8c4d3260e0800b256b9f10a2195fe3804fcc3403e11b3abb6303c5c659104d15cbeebc1f2d91d496732af776f5374ed73b779db06110673f8648e'
            '2517312b5a11bd147b3f17e115cbd28568aed1a1e3575f528f23077b143f94afbabd093828ef9e60c7ad0232ad5961d38eefc32ab62cb81c5980d217194e1b2c'
            '2572fc73e83e1eabc0fa96d3784173898f93ee69fcb0c236e9d154b36b9d76c89eb56e0579e937efac3f60bb162f3ab279eae4e07833b5207b62f8a88a7a8567'
            'd495686b7993dbc3f92de5e0198d06d5248d987c4580f9814bb784a6593cd2ec1447e735472ed0ef80371a25f405ca4aa6fa8825721ffb89472fec704b1ad05b')


prepare() {
  cd "$srcdir"/tdesktop-${pkgver%.*}-full/
  for p in "$srcdir"/yukigram-${pkgver}/tdesktop/cur/*.patch;do
    patch -Np1 <"$p"
  done
  patch -Np1 < "$srcdir"/0000-Fix-Pony-fix-lang-res-file-loc.patch

  local _patches="$srcdir/tdesktop-${pkgver%.*}-full/Telegram/ThirdParty/patches"

  cd "$srcdir/tg_owt"
  git rm src/third_party/{abseil-cpp,libsrtp}

  git submodule init
  git submodule set-url src/third_party/libyuv "$srcdir/libyuv"
  git submodule set-url src/third_party/sframe/src "$srcdir/sframe"
  git -c protocol.file.allow=always submodule update
  sed -i -E 's/(^|[^:])\bnullptr_t\b/\1std::nullptr_t/g' src/rtc_base/ssl_stream_adapter.h
  sed -i 's/stream_config\.rtx\.emplace()/stream_config.rtx.emplace(decltype(stream_config.rtx)::value_type{})/' src/call/rtp_config.cc
  patch -d "$srcdir/wallet-engine" -Np1 -i "$_patches/wallet-engine.patch"
  cargo fetch --locked --manifest-path "$srcdir/wallet-engine/bindgen/cpp/bindgen/Cargo.toml" --target host-tuple

  install -Dm644 "$_patches"/tdesktop_rust/Cargo.{toml,lock} -t "$srcdir/tdesktop_rust/"
  install -Dm644 "$srcdir/tdesktop-rust.lib.rs" "$srcdir/tdesktop_rust/src/lib.rs"

  cd "$srcdir/tdesktop_rust"
  cargo fetch --locked --target host-tuple
  cargo fetch --locked --manifest-path "$srcdir/tdesktop-${pkgver%.*}-full/Telegram/ThirdParty/twidget/rust/Cargo.toml" --target host-tuple
}

_build_tdesktop_rust() {
  cd "$srcdir/tdesktop_rust"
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
  cmake -S "$srcdir/td" -B "$srcdir/td/build" -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX="$srcdir/td/install" \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -Wno-dev \
    -DCMAKE_AR=/usr/bin/llvm-ar \
    -DCMAKE_RANLIB=/usr/bin/llvm-ranlib \
    -DCMAKE_LINKER_TYPE=MOLD \
    -DCMAKE_PCH_INSTANTIATE_TEMPLATES=ON \
    -DTD_E2E_ONLY=ON
  cmake --build "$srcdir/td/build"
  cmake --install "$srcdir/td/build"
}

_build_tg_owt() {
  # Upstream stated that only static builds are really supported so that's what we'll do.
  # https://github.com/desktop-app/tg_owt/issues/75#issuecomment-992061171
  cmake -S "$srcdir/tg_owt" -B "$srcdir/tg_owt/build" -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX="$srcdir/tg_owt/install" \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_AR=/usr/bin/llvm-ar \
    -DCMAKE_RANLIB=/usr/bin/llvm-ranlib \
    -DCMAKE_LINKER_TYPE=MOLD \
    -DBUILD_SHARED_LIBS=OFF
  cmake --build "$srcdir/tg_owt/build"
  cmake --install "$srcdir/tg_owt/build"
}

build() {
  export CC=clang
  export CXX=clang++
  export AR=llvm-ar
  export RANLIB=llvm-ranlib
  export NM=llvm-nm
  export RUSTFLAGS="-C linker=clang -C link-arg=-fuse-ld=mold -C debuginfo=0"
  export LDFLAGS="$LDFLAGS -fuse-ld=mold"

  export CFLAGS="$CFLAGS -DNDEBUG -g0 -Wno-nullability-completeness"
  export CXXFLAGS="$CXXFLAGS -DNDEBUG -g0 -Wno-nullability-completeness"

  local makepkg_jobs
  if [[ "$MAKEFLAGS" =~ -j[[:space:]]*([0-9]+) ]]; then
    makepkg_jobs="${BASH_REMATCH[1]}"
  else
    makepkg_jobs=$(nproc)
  fi

  local mem_jobs=$(awk '/MemTotal/ {print int($2 / 1024 / 1024 / 1.2)}' /proc/meminfo)
  (( mem_jobs < 1 )) && mem_jobs=1

  local jobs=$(( mem_jobs < makepkg_jobs ? mem_jobs : makepkg_jobs ))

  export CMAKE_BUILD_PARALLEL_LEVEL="$jobs"
  export CARGO_BUILD_JOBS="$jobs"
  export CARGO_PROFILE_RELEASE_DEBUG=0
  export CARGO_PROFILE_RELEASE_LTO=off
  export CARGO_PROFILE_RELEASE_OPT_LEVEL=2
  export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16

  _build_tdesktop_rust
  _build_td
  _build_tg_owt

  cmake -S "$srcdir/tdesktop-${pkgver%.*}-full" -B "$srcdir/build" -G Ninja \
    -DCMAKE_VERBOSE_MAKEFILE=ON \
    -DCMAKE_INSTALL_PREFIX="/usr" \
    -DCMAKE_INSTALL_LIBEXECDIR=lib \
    -Dtde2e_DIR="$srcdir/td/install/lib/cmake/tde2e" \
    -Dtg_owt_DIR="$srcdir/tg_owt/install/lib/cmake/tg_owt" \
    -DCMAKE_PREFIX_PATH="$srcdir/tdesktop_rust/install" \
    -DCMAKE_AR=/usr/bin/llvm-ar \
    -DCMAKE_RANLIB=/usr/bin/llvm-ranlib \
    -DCMAKE_LINKER_TYPE=MOLD \
    -DCMAKE_BUILD_TYPE=None \
    -DDESKTOP_APP_USE_PACKAGED_FONTS=ON \
    -DTDESKTOP_API_ID=611335 \
    -DCMAKE_PCH_INSTANTIATE_TEMPLATES=ON \
    -DTDESKTOP_API_HASH=d524b414d21f4d37f08684c1df41ac9c \
    -DCMAKE_JOB_POOLS="link_pool=2" \
    -DCMAKE_JOB_POOL_LINK=link_pool

  cmake --build "$srcdir/build"
}

package() {
  DESTDIR="$pkgdir" cmake --install "$srcdir/build"
}
