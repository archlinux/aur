# Maintainer: Akusen <akudesyn@gmail.com>
pkgname=fitocromo
pkgver=1.0.3
pkgrel=1
pkgdesc="Image and video viewer for Linux, a Genoma app in Bioma's style"
arch=('any')
url="https://github.com/AkusenArcade/Fitocromo"
license=('MIT')
# genoma decodes the pictures (libheif, JPEG XL), plays the videos
# (GStreamer) and draws the window.
depends=('genoma>=0.1.43' 'hicolor-icon-theme' 'xdg-utils')
optdepends=('gst-libav: videos in H.264, H.265 and most other codecs'
            'gst-plugin-va: videos decoded on the GPU'
            'gst-plugins-bad: AV1 and other video codecs')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c3a0d1eb20eb7a7e9031d85abc410c33f0747b03ae3919fbe1151e4fc39c776f')

package() {
  cd "Fitocromo-$pkgver"
  install -dm755 "$pkgdir/usr/share/fitocromo"
  cp -r genoma/. "$pkgdir/usr/share/fitocromo/"
  install -Dm755 fitocromo                       "$pkgdir/usr/bin/fitocromo"
  install -Dm644 dev.akusen.fitocromo.desktop    "$pkgdir/usr/share/applications/dev.akusen.fitocromo.desktop"
  install -Dm644 assets/fitocromo.svg            "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.akusen.fitocromo.svg"
  install -Dm644 LICENSE                         "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
