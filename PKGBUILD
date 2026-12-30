pkgbase=skwd-wall-v2
pkgname=(skwd-wall-v2 skwd-deck skwd-paper skwd-lens)
pkgver=1.0.1
pkgrel=1
pkgdesc='Native Skwd wallpaper suite v2 packages'
arch=(x86_64)
url='https://github.com/liixini/skwd-wall/tree/v2'
license=(MIT)
makedepends=(
  cargo clang gcc lld pkgconf curl nasm patchelf python
  alsa-lib dav1d libdrm libglvnd libpulse libva libxkbcommon libyuv zlib
  shaderc vulkan-headers vulkan-icd-loader wayland wayland-protocols
)
options=(!debug !lto)
source=("skwd-suite-1.0.1.tar.xz::https://github.com/liixini/skwd-wall/releases/download/v1.0.1/skwd-suite-1.0.1.tar.xz")
sha256sums=('51c52378769874b581a52e2293aa115138b6c1d9d0cdf65fa828f7dfe1dacb2f')

build() {
  cd "skwd-suite-1.0.1"
  export CARGO_PROFILE_RELEASE_STRIP=symbols
  export SKWD_USE_LLD=1
  ./distribution/build.sh all
}

package_skwd-wall-v2() {
  pkgdesc='GPU-rendered graphical client for the Skwd wallpaper suite v2'
  depends=(fontconfig gcc-libs libxkbcommon skwd-deck skwd-paper vulkan-icd-loader wayland)
  optdepends=(
    'skwd-lens: semantic wallpaper search'
    'skwd-paper-plasma: KDE Plasma wallpaper integration'
    'zenity: file chooser when no desktop portal provides one'
  )
  cd "skwd-suite-1.0.1"
  ./distribution/install.sh wall "$pkgdir"
}

package_skwd-deck() {
  pkgdesc='Control daemon and tools for the Skwd wallpaper suite v2'
  install=skwd-deck.install
  depends=(gcc-libs skwd-paper)
  optdepends=(
    'skwd-deck-steamworks: Steam Client Workshop backend'
    'skwd-drawing-model: most accurate Drawing models, made for a graphics card'
    'skwd-drawing-model-light: lighter Drawing models that run on the processor'
    'skwd-lens: semantic wallpaper search'
    'steamcmd: alternative Steam Workshop backend'
  )
  cd "skwd-suite-1.0.1"
  ./distribution/install.sh deck "$pkgdir"
}

package_skwd-paper() {
  pkgdesc='Still, video, and Wallpaper Engine renderers for Skwd v2'
  depends=(alsa-lib dav1d fontconfig freetype2 gcc-libs libdrm libglvnd libpulse libva libxkbcommon libyuv shaderc vulkan-icd-loader wayland zlib)
  cd "skwd-suite-1.0.1"
  ./distribution/install.sh paper "$pkgdir"
}

package_skwd-lens() {
  pkgdesc='Optional semantic wallpaper search engine for Skwd v2'
  depends=(gcc-libs skwd-lens-model)
  cd "skwd-suite-1.0.1"
  ./distribution/install.sh lens "$pkgdir"
}
