# Maintainer: Finn Künstner <finn dot kuenstner at gmail dot com>

pkgname=wallpaper-engine-kde-plugin
pkgver=0.9.0
pkgrel=1
pkgdesc='KDE Plasma 6 wallpaper plugin that plays wallpapers from Wallpaper Engine'
arch=('x86_64')
url='https://github.com/RainyPixel/wallpaper-engine-kde-plugin'
license=('GPL-2.0-only')
depends=(
  'ffmpeg'
  'freetype2'
  'glibc'
  'kcmutils'
  'kdeclarative'
  'kirigami'
  'libgcc'
  'libplasma'
  'libpulse'
  'libstdc++'
  'lz4'
  'mpv'
  'plasma-workspace'
  'plasma5support'
  'qt6-5compat'
  'qt6-base'
  'qt6-declarative'
  'qt6-multimedia'
  'qt6-webchannel'
  'qt6-webengine'
  'vulkan-icd-loader'
)
makedepends=(
  'cmake'
  'extra-cmake-modules'
  'ninja'
  'python'
  'vulkan-headers'
)
optdepends=(
  'gamemode: pause wallpapers while a game runs'
  'gst-libav: video wallpapers with the GStreamer backend of Qt Multimedia'
  'steam: Wallpaper Engine and its Workshop wallpapers'
  'vulkan-driver: scene wallpapers'
)
conflicts=('plasma6-wallpapers-wallpaper-engine')
_eigen=5.0.1
_glslang=16.6.0
_json=3.12.0
_miniaudio=0.11.26
_spirv_reflect=1.4.363.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "eigen-$_eigen.tar.gz::https://gitlab.com/libeigen/eigen/-/archive/$_eigen/eigen-$_eigen.tar.gz"
        "glslang-$_glslang.tar.gz::https://github.com/KhronosGroup/glslang/archive/refs/tags/$_glslang.tar.gz"
        "json-$_json.tar.xz::https://github.com/nlohmann/json/releases/download/v$_json/json.tar.xz"
        "miniaudio-$_miniaudio.tar.gz::https://github.com/mackron/miniaudio/archive/refs/tags/$_miniaudio.tar.gz"
        "spirv-reflect-$_spirv_reflect.tar.gz::https://github.com/KhronosGroup/SPIRV-Reflect/archive/refs/tags/vulkan-sdk-$_spirv_reflect.tar.gz")
sha256sums=('c8edcc450ef9b5503386cd80f55387531d5c1fc879b8a471c98fb767491daa7c'
            'e9c326dc8c05cd1e044c71f30f1b2e34a6161a3b6ecf445d56b53ff1669e3dec'
            '9c09b901149c729df745057dafa815278aaa101b84d2b6e14f16a42de52f97f2'
            '42f6e95cad6ec532fd372391373363b62a14af6d771056dbfc86160e6dfff7aa'
            '838ba55a21c9142adf7b76bdc4351e5cd8b7ae128f46b25ec25f94ae9969c600'
            'e0b2914648ab2eac1c83851911199e73f868d966e183531e4c227a258ea07bc6')

prepare() {
  cd "$pkgname-$pkgver/src/backend_scene/third_party"

  rm -rf Eigen SPIRV-Reflect glslang miniaudio nlohmann
  ln -s "$srcdir/eigen-$_eigen" Eigen
  ln -s "$srcdir/SPIRV-Reflect-vulkan-sdk-$_spirv_reflect" SPIRV-Reflect
  ln -s "$srcdir/glslang-$_glslang" glslang
  ln -s "$srcdir/miniaudio-$_miniaudio" miniaudio
  ln -s "$srcdir/json" nlohmann
}

build() {
  cmake -B build -S "$pkgname-$pkgver" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -Wno-dev
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
