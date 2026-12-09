# Maintainer: 7pxvr <grigorijl015@gmail.com>

pkgname=cuewire
pkgver=0.3.5
pkgrel=1
pkgdesc="A native Linux soundboard and PipeWire audio router"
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
makedepends=(
  'cmake'
  'git'
  'ninja'
  'pkgconf'
)
provides=('soundux' 'soundux-mod')
conflicts=('cuewire-bin' 'soundux' 'soundux-git' 'soundux-mod')
options=('!debug')
source=("git+https://github.com/7pxvr/Cuewire.git#tag=${pkgver}")
sha256sums=('SKIP')

prepare() {
  cd "${srcdir}/Cuewire"
  git submodule update --init --recursive -- \
    lib/json \
    lib/miniaudio \
    lib/fancypp \
    lib/semver \
    lib/lockpp \
    lib/backward-cpp
}

build() {
  cmake -S "${srcdir}/Cuewire" -B "${srcdir}/build" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release
  cmake --build "${srcdir}/build"
}

package() {
  DESTDIR="${pkgdir}" cmake --install "${srcdir}/build"

  install -Dm644 "${srcdir}/Cuewire/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -d "${pkgdir}/usr/bin"
  ln -s /opt/cuewire/cuewire "${pkgdir}/usr/bin/cuewire"
  ln -s /opt/cuewire/cuewire "${pkgdir}/usr/bin/soundux"
  ln -s /opt/cuewire/cuewire "${pkgdir}/usr/bin/soundux-mod"
}
