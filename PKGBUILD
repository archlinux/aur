##Copied from official telegram-desktop PKGBUILD.
##If you spot any issues, please don't hesitate to email me.
##Email: pony at just-a-pony dot net
pkgname=yukigram-desktop-clang
pkgver=7.4.7.0
pkgrel=2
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
  'tlottie'
  'ttf-opensans'
  'xxhash'
  'zlib'
    )
makedepends=(
  'boost'
  'boost-libs'
  'cargo'
  'clang'
  'cmake'
  'git'
  'glib2-devel'
  'gobject-introspection'
  'just'
  'gperf'
  'libtg_owt'
  'microsoft-gsl'
  'mold'
  'ninja'
  'python'
  'qt6-shadertools'
  'range-v3'
  'tl-expected'
  'vulkan-headers'
)
optdepends=(
  'geoclue: geoinformation support'
  'enchant: system spellcheck dictionaries support'
  'crow-translate: translation provider'
  'webkit2gtk-4.1: embedded browser features provided by webkit2gtk-4.1 (gtk3)'
  'webkitgtk-6.0: embedded browser features provided by webkitgtk-6.0 (gtk4)'
  'xdg-desktop-portal: desktop integration'
)

_td_commit=e7ac61dd69409c31b3c8c7367b33b07eecce701f
_wallet_engine_patch_commit=8a28b8433af70771c3d101c776ad837a94bd47ec
_wallet_engine_ver=0.0.7
source=(
  "https://github.com/telegramdesktop/tdesktop/releases/download/v${pkgver%.*}/tdesktop-${pkgver%.*}-full.tar.gz"
  "git+https://github.com/tdlib/td.git#commit=${_td_commit}"
  wallet-engine-${_wallet_engine_ver}.tar.gz::https://github.com/i582/wallet-engine/archive/refs/tags/v${_wallet_engine_ver}.tar.gz
  "https://github.com/yukigram/yukigram/archive/refs/tags/v${pkgver}.tar.gz"
  wallet-engine-${_wallet_engine_patch_commit}.patch::https://github.com/desktop-app/patches/raw/${_wallet_engine_patch_commit}/wallet-engine.patch
  "0000-Fix-Pony-fix-lang-res-file-loc.patch"
  "0001-Fix-Pony-rename-TelegramWidgetHelper.patch"
)

sha512sums=('63e1649120de004530961b9fae6a3a0cb015af8ad24d2aba60bf2187e442a7a2cad02a876682a3b1bd8e6526de0c8b1457890caad6be0f18d935a3e832fe3702'
            'b77517cefa298b6420890a060fc917fb0d95ebf7b2c2a60fc491203859da3296fe33229ea03f53032642ed0eb14ef118916f9099ed0f0ba7c643dcb684d1d891'
            'f1a38de20459c5b780c98aaab037fdf34357980e7f3b93c4b523636d016ca4ffc9d9679c2ee4a246b138ef0474b8190d2db1874b204c006b0f30b3c950c62ff6'
            '0e17974dec76273360820f8f3b5326c382100e1904ffe6f821b03dbd6719f0bf745947987bea1608e709228cfb3d217be504fc967fe0c90dcf4f3b0e19d21a74'
            '02a56630652d9fbf80a78a4aba46d64a6a32cc9768dab8465a5ede75686895d10716b9ade03957eefdbec50abb4d93788352bf507f782a7e9b9f890ff2eca91d'
            '392c4ca2a7b6dc276a49f5281949ec4f96707c881113441c1c717e5fd6cc689a85634a49bbd6f55150d09340be298cb25bf2b5d54b1a2fe87b5baa87f1c0ea72'
            '5413351933ab2a444acca873a8f727981f4635cad0dfb7863b2d62643331ca390afe8915aa07ee57b4c91841dcdc05945724760684a971ff2868a35e72614552')


prepare() {
  cd "$srcdir"/tdesktop-${pkgver%.*}-full/
  for p in "$srcdir"/yukigram-${pkgver}/tdesktop/cur/*.patch;do
    patch -Np1 <"$p"
  done
  patch -Np1 < "$srcdir"/0000-Fix-Pony-fix-lang-res-file-loc.patch
  
  cd "$srcdir"/wallet-engine-${_wallet_engine_ver}
  patch -Np1 -i "$srcdir"/wallet-engine-${_wallet_engine_patch_commit}.patch
  patch -Np1 -i "$srcdir"/0001-Fix-Pony-rename-TelegramWidgetHelper.patch
}

build() {

  export CC=clang
  export CXX=clang++
  export RUSTFLAGS="-C linker=clang -C link-arg=-fuse-ld=mold"
  export LDFLAGS="$LDFLAGS -flto=thin -fuse-ld=mold -Wl,--icf=safe"

  export CFLAGS="$CFLAGS -flto=thin"
  export CXXFLAGS="$CXXFLAGS -flto=thin"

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
  export CARGO_BUILD_PROFILE=release
  export CARGO_PROFILE_RELEASE_LTO=thin
  export CARGO_PROFILE_RELEASE_OPT_LEVEL=2
  export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=4
  cd wallet-engine-${_wallet_engine_ver}
  just build
  just bindings-cpp
  install -Dm644 target/release/libwallet_engine.a -t install/lib/
  install -Dm644 bindings/cpp-experimental/* -t install/include/wallet_engine/
  cd ..

  cmake -S td -B td/build \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX="$PWD/td/install" \
    -Wno-dev \
    -DCMAKE_LINKER_TYPE=MOLD \
    -DCMAKE_PCH_INSTANTIATE_TEMPLATES=ON \
    -DTD_E2E_ONLY=ON
  cmake --build td/build  -j "$jobs"
  cmake --install td/build


  cmake -B build -S tdesktop-${pkgver%.*}-full -G Ninja \
    -DCMAKE_VERBOSE_MAKEFILE=ON \
    -DCMAKE_INSTALL_PREFIX="/usr" \
    -DCMAKE_INSTALL_LIBEXECDIR=lib \
    -Dtde2e_DIR="$PWD/td/install/lib/cmake/tde2e" \
    -DCMAKE_PREFIX_PATH="$PWD/wallet-engine-${_wallet_engine_ver}/install" \
    -DCMAKE_LINKER_TYPE=MOLD \
    -DCMAKE_BUILD_TYPE=Release \
    -DDESKTOP_APP_USE_PACKAGED_FONTS=ON \
    -DTDESKTOP_API_ID=611335 \
    -DCMAKE_PCH_INSTANTIATE_TEMPLATES=ON \
    -DTDESKTOP_API_HASH=d524b414d21f4d37f08684c1df41ac9c \
    -DCMAKE_JOB_POOLS="link_pool=2" \
    -DCMAKE_JOB_POOL_LINK=link_pool

  cmake --build build -j "$jobs"
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
