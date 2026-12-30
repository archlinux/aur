# Maintainer: Akusen <akudesyn@gmail.com>
pkgname=fitocromo
pkgver=1.1.1
pkgrel=2
pkgdesc="Image and video viewer for Linux, a Genoma app in Bioma's style"
arch=('any')
url="https://github.com/AkusenArcade/Fitocromo"
license=('MIT')
# genoma decodes the pictures (libheif, JPEG XL), plays the videos
# (GStreamer) and draws the window.
depends=('genoma>=0.1.65' 'genoma<2' 'hicolor-icon-theme' 'xdg-utils')
optdepends=('gst-libav: videos in H.264, H.265 and most other codecs'
            'gst-plugin-va: videos decoded on the GPU'
            'gst-plugins-bad: AV1 and other video codecs')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('50c984c6b76424860530eacd09f162ccc8ea7f2b7192f1dd354e4a34cd52a6d6')

package() {
  cd "Fitocromo-$pkgver"
  install -dm755 "$pkgdir/usr/share/fitocromo"
  cp -r genoma/. "$pkgdir/usr/share/fitocromo/"
  install -Dm755 fitocromo                       "$pkgdir/usr/bin/fitocromo"
  install -Dm644 dev.akusen.fitocromo.desktop    "$pkgdir/usr/share/applications/dev.akusen.fitocromo.desktop"
  install -Dm644 assets/fitocromo.svg            "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.akusen.fitocromo.svg"
  install -Dm644 LICENSE                         "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
