# Maintainer: 7pxvr <grigorijl015@gmail.com>

pkgname=cuewire-bin
pkgver=0.3.5
pkgrel=1
pkgdesc="A native Linux soundboard and PipeWire audio router (prebuilt binary)"
arch=('x86_64')
url="https://github.com/7pxvr/Cuewire"
license=('GPL-3.0-only')
depends=(
  'brotli'
  'hicolor-icon-theme'
  'libelf'
  'libpulse'
  'libx11'
  'libxi'
  'libxtst'
  'pipewire'
  'qt6-base'
  'qt6-svg'
  'zlib'
)
optdepends=(
  'ffmpeg: audio recording, trimmed clip export, and drag-and-drop format conversion'
  'yt-dlp: built-in URL audio downloader'
)
provides=('cuewire' 'soundux' 'soundux-mod')
conflicts=('cuewire' 'soundux' 'soundux-git' 'soundux-mod')
options=('!strip' '!debug')
source=("cuewire-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst::https://github.com/7pxvr/Cuewire/releases/download/${pkgver}/cuewire-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst")
sha256sums=('4746c0c494e4c28820984e02891141f6deac5834dce270ca8313279b4a711c8c')

package() {
  cp -a "${srcdir}/opt" "${pkgdir}/"
  cp -a "${srcdir}/usr" "${pkgdir}/"
}
