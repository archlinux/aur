# Maintainer: kupitman (kupitmanz@proton.me)

pkgname=streamtube
pkgver=1.0.7
pkgrel=1
pkgdesc='Native desktop YouTube client with SponsorBlock, DeArrow and Return YouTube Dislike'
arch=('x86_64')
url='https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop'
license=('MIT')
options=('!debug' '!lto')
depends=(
  'fontconfig'
  'freetype2'
  'gcc-libs'
  'glibc'
  'libx11'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'mpv'
  'vulkan-icd-loader'
  'wayland'
)
makedepends=(
  'pkgconf'
  'rust'
)
optdepends=(
  'ffmpeg: transcode and merge downloaded audio/video streams'
  'yt-dlp: downloads and fallback stream extraction'
  'deno: faster JavaScript challenge solving when signed in'
  'nodejs: faster JavaScript challenge solving when signed in'
)
conflicts=('streamtube-bin')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('34f69ae03f760760ee439c6fb8c29b4fdeff5e5fe7937771f35388f143040f52')

build() {
  cd "${srcdir}/Stream-Tube-Desktop-${pkgver}"
  cargo build --release --locked
}

package() {
  cd "${srcdir}/Stream-Tube-Desktop-${pkgver}"

  install -Dm755 target/release/streamtube "${pkgdir}/usr/bin/streamtube"
  install -Dm644 packaging/linux/streamtube.desktop \
    "${pkgdir}/usr/share/applications/streamtube.desktop"
  install -Dm644 assets/logo.png \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/streamtube.png"
  install -Dm644 assets/logo.svg \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/streamtube.svg"
  install -Dm644 packaging/linux/io.github.avaneesh_inamdar.StreamTube.metainfo.xml \
    "${pkgdir}/usr/share/metainfo/io.github.avaneesh_inamdar.StreamTube.metainfo.xml"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
