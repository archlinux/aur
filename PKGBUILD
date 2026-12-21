# Maintainer: Kanehekili (mat dot wegmann at gmail dot com)
pkgname=videocut
pkgver=4.1.0
pkgrel=1
pkgdesc="Fast mp4/matroska/Av1/webm/mp2/mpts lossless Video cutter"
url="https://github.com/kanehekili/VideoCut"
license=('GPL-3.0-or-later')
depends=('python-pyqt6' 'mpv' 'ffmpeg>=2:6.0' 'python-pillow')
arch=('x86_64')
source=(https://github.com/kanehekili/VideoCut/releases/download/4.1.0/videocut4.1.0.tar)
sha256sums=(c336beaba50a73c430e7f1a85fb0c68eaea131f232f86afd3fdf6dafa7a2ecfd)

build() {
  CC=gcc make -C "${pkgname}"
}

package() {
  make -C "${pkgname}" install DESTDIR="${pkgdir}"
  make -C "${pkgname}" clean
}
