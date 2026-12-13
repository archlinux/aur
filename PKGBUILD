# Maintainer: Kanehekili (mat dot wegmann at gmail dot com)
pkgname=videocut
pkgver=4.0.1
pkgrel=1
pkgdesc="Fast mp4/matroska/Av1/webm/mp2/mpts lossless Video cutter"
url="https://github.com/kanehekili/VideoCut"
license=('GPL-3.0-or-later')
depends=('python-pyqt6' 'mpv' 'ffmpeg>=2:6.0' 'python-pillow')
arch=('x86_64')
source=(https://github.com/kanehekili/VideoCut/releases/download/4.0.1/videocut4.0.1.tar)
sha256sums=(5cce34bb13e2390b21a99ca7d5c2a8b775826e442663bb1b82adc619cf97f1a5)

build() {
  CC=gcc make -C "${pkgname}"
}

package() {
  make -C "${pkgname}" install DESTDIR="${pkgdir}"
  make -C "${pkgname}" clean
}
