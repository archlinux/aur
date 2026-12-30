# Use environment variable MAKEPKG_AYUGRAM_API_ID and MAKEPKG_AYUGRAM_API_HASH to override default values

# Pinned commits can be found in Telegram/build/docker/centos_env/Dockerfile:
# https://github.com/AyuGram/AyuGramDesktop/blob/dev/Telegram/build/docker/centos_env/Dockerfile
# tg_owt in the docker file is too old, use 1:r513.a9d098a-1 used be in extra instead.
_tg_owt_commit=a9d098a8f126dff818889d56f4241d7d2aaac9c1
_td_commit=51743dfd01dff6179e2d8f7095729caa4e2222e9

_libyuv_commit=04821d1e7d60845525e8db55c7bcd41ef5be9406
_crc32c_commit=21fc8ef30415a635e7351ffa0e5d5367943d4a94

pkgname=ayugram-desktop
pkgver=7.2.9
pkgrel=4
pkgdesc="Desktop Telegram client with good customization and Ghost mode."
arch=("x86_64" "aarch64")
url="https://github.com/AyuGram/AyuGramDesktop"
license=("GPL-3.0-or-later WITH OpenSSL-exception")
depends=('abseil-cpp'
         'ada'
         'cmark-gfm'
         'ffmpeg'
         'glib2'
         'glibc'
         'hicolor-icon-theme'
         'hunspell'
         'kcoreaddons'
         'libavif'
         'libdrm' # libdrm is dynamically loaded via dlopen by tg_owt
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
         'qt6-base'
         'qt6-declarative'
         'qt6-imageformats'
         'qt6-svg'
         'qt6-wayland'
         'rnnoise'
         'tlottie'
         'xxhash'
         'zlib')
makedepends=('boost'
             'boost-libs'
             'cmake'
             'glib2-devel'
             'gobject-introspection'
             'qt6-shadertools'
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
             'yasm')
optdepends=('geoclue: geoinformation support'
            'crow-translate: translation provider'
            'webkit2gtk-4.1: embedded browser features provided by webkit2gtk-4.1 (gtk3)'
            'webkitgtk-6.0: embedded browser features provided by webkitgtk-6.0 (gtk4)'
            'xdg-desktop-portal: desktop integration')
source=("AyuGram-$pkgver-full.tar.gz::https://github.com/AyuGram/AyuGramDesktop/releases/download/v$pkgver/AyuGramDesktop-$pkgver-full.tar.gz"
        "td-$_td_commit.tar.gz::https://github.com/tdlib/td/archive/$_td_commit.tar.gz"
        "tg_owt-$_tg_owt_commit.tar.gz::https://github.com/desktop-app/tg_owt/archive/$_tg_owt_commit.tar.gz"
        "libyuv-$_libyuv_commit.tar.gz::https://gitlab.com/chromiumsrc/libyuv/-/archive/$_libyuv_commit/libyuv-$_libyuv_commit.tar.gz"
        "crc32c-$_crc32c_commit.tar.gz::https://github.com/google/crc32c/archive/$_crc32c_commit.tar.gz")

sha256sums=('ead2665a32f38277e76d3041a5b780100afa0d87b7b1440c1278c5229936a842'
            'f2c6b92533ba41a024b9fdb86d346c8bfc876d5961738ad463effbd844d61405'
            '173677891645ed95aaea82a1cabde2f2799bf082688eca587c17755341fef5f8'
            'eadc1c7276135320f42a22599f23a2f55419e1d90a3c6a4c58cd1586f7b83bff'
            '97d404992dcab9ab6be56067a37889b0cba1ea6cabcc2bc3feeb0131ee35a340')

prepare() {
    cd tg_owt-$_tg_owt_commit
    cp -r "../libyuv-$_libyuv_commit/." src/third_party/libyuv
    cp -r "../crc32c-$_crc32c_commit/." src/third_party/crc32c/src
    rmdir src/third_party/{abseil-cpp,libsrtp}
}
build() {
    cmake -B tg_owt-$_tg_owt_commit/build -S tg_owt-$_tg_owt_commit \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX="$srcdir/tg_owt-$_tg_owt_commit/install" \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DBUILD_SHARED_LIBS=OFF
    cmake --build tg_owt-$_tg_owt_commit/build
    cmake --install tg_owt-$_tg_owt_commit/build
    cmake -B td-$_td_commit/build -S td-$_td_commit \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX="$PWD/td-$_td_commit/install" \
        -Wno-dev \
        -DTD_E2E_ONLY=ON
    cmake --build td-$_td_commit/build
    cmake --install td-$_td_commit/build  
    # https://github.com/AyuGram/AyuGramDesktop/blob/dev/docs/building-linux.md#building-the-project
    # for API_ID and API_HASH
    cmake -B build -S "AyuGramDesktop-$pkgver-full" -G Ninja \
        -DCMAKE_INSTALL_PREFIX="/usr" \
        -DCMAKE_BUILD_TYPE=None \
        -DTDESKTOP_API_ID="${MAKEPKG_AYUGRAM_API_ID:-2040}" \
        -DTDESKTOP_API_HASH="${MAKEPKG_AYUGRAM_API_HASH:-b18441a1ff607e10a989891a5462e627}" \
        -DDESKTOP_APP_DISABLE_AUTOUPDATE=True \
        -Dtde2e_DIR="$PWD/td-$_td_commit/install/lib/cmake/tde2e" \
        -Dtg_owt_DIR="$PWD/tg_owt-$_tg_owt_commit/install/lib/cmake/tg_owt"
    cmake --build build
}
package() {
    DESTDIR="$pkgdir" cmake --install build
}
