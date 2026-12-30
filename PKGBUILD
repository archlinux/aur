pkgbase=skwd-suite-bin
pkgname=(skwd-wall-v2-bin skwd-deck-bin skwd-paper-bin skwd-lens-bin)
pkgver=1.0.1
pkgrel=1
pkgdesc='Prebuilt native Skwd wallpaper suite packages'
arch=(x86_64)
url='https://github.com/liixini/skwd-wall'
license=(MIT)
options=(!debug !strip)
source_x86_64=(
  'skwd-wall-v2-1.0.1-1-x86_64.pkg.tar.zst::https://github.com/liixini/skwd-wall/releases/download/v1.0.1/skwd-wall-v2-1.0.1-1-x86_64.pkg.tar.zst'
  'skwd-deck-1.0.1-1-x86_64.pkg.tar.zst::https://github.com/liixini/skwd-wall/releases/download/v1.0.1/skwd-deck-1.0.1-1-x86_64.pkg.tar.zst'
  'skwd-paper-1.0.1-1-x86_64.pkg.tar.zst::https://github.com/liixini/skwd-wall/releases/download/v1.0.1/skwd-paper-1.0.1-1-x86_64.pkg.tar.zst'
  'skwd-lens-1.0.1-1-x86_64.pkg.tar.zst::https://github.com/liixini/skwd-wall/releases/download/v1.0.1/skwd-lens-1.0.1-1-x86_64.pkg.tar.zst'
)
noextract=(
  'skwd-wall-v2-1.0.1-1-x86_64.pkg.tar.zst'
  'skwd-deck-1.0.1-1-x86_64.pkg.tar.zst'
  'skwd-paper-1.0.1-1-x86_64.pkg.tar.zst'
  'skwd-lens-1.0.1-1-x86_64.pkg.tar.zst'
)
sha256sums_x86_64=(
  '0bdda09afba6ce2412c7718aa7d538644959e801cd9570efc4280d68711bf7e6'
  '0b8b89e3f485572c6576bd938c6e183cd97c74d2177e9497d68582ebe8f4853b'
  'b1dd3dce2b6a10db74e075e8957a659b7963f3aaaa14cbe8304afd903d060dc8'
  '26efbe87c9acbb11e8e4f0b7536627f214e3cf85c05f2a44c1755cdf3e8b885f'
)

prepare() {
  local component archive
  while read -r component archive; do
    mkdir -p "$srcdir/$component"
    bsdtar -xf "$srcdir/$archive" -C "$srcdir/$component" \
      --exclude .BUILDINFO --exclude .MTREE --exclude .PKGINFO
  done <<EOF
wall skwd-wall-v2-1.0.1-1-x86_64.pkg.tar.zst
deck skwd-deck-1.0.1-1-x86_64.pkg.tar.zst
paper skwd-paper-1.0.1-1-x86_64.pkg.tar.zst
lens skwd-lens-1.0.1-1-x86_64.pkg.tar.zst
EOF
}

_install_prebuilt() {
  local component=$1
  mkdir -p "$pkgdir/usr"
  cp -a --no-preserve=ownership "$srcdir/$component/usr/." "$pkgdir/usr/"
}

package_skwd-wall-v2-bin() {
  pkgdesc='Prebuilt GPU-rendered graphical client for the Skwd wallpaper suite v2'
  depends=(fontconfig gcc-libs libxkbcommon skwd-deck-bin skwd-paper-bin vulkan-icd-loader wayland)
  optdepends=('skwd-lens-bin: semantic wallpaper search' 'skwd-paper-plasma: KDE Plasma wallpaper integration' 'zenity: file chooser when no desktop portal provides one')
  provides=("skwd-wall-v2=$pkgver")
  conflicts=(skwd-wall-v2)
  _install_prebuilt wall
}

package_skwd-deck-bin() {
  pkgdesc='Prebuilt control daemon and tools for the Skwd wallpaper suite'
  install=skwd-deck.install
  depends=(gcc-libs skwd-paper-bin)
  optdepends=('skwd-deck-steamworks: Steam Client Workshop backend' 'skwd-drawing-model: most accurate Drawing models, made for a graphics card' 'skwd-drawing-model-light: lighter Drawing models that run on the processor' 'skwd-lens-bin: semantic wallpaper search' 'steamcmd: alternative Steam Workshop backend')
  provides=("skwd-deck=$pkgver")
  conflicts=(skwd-deck)
  _install_prebuilt deck
}

package_skwd-paper-bin() {
  pkgdesc='Prebuilt still, video, and Wallpaper Engine renderers for Skwd'
  depends=(alsa-lib dav1d fontconfig freetype2 gcc-libs libdrm libglvnd libpulse libva libxkbcommon libyuv shaderc vulkan-icd-loader wayland zlib)
  
  provides=("skwd-paper=$pkgver")
  conflicts=(skwd-paper)
  _install_prebuilt paper
}

package_skwd-lens-bin() {
  pkgdesc='Prebuilt optional semantic wallpaper search engine for Skwd'
  depends=(gcc-libs skwd-lens-model)
  
  depends+=(skwd-lens-model)
  provides=("skwd-lens=$pkgver")
  conflicts=(skwd-lens)
  _install_prebuilt lens
}
