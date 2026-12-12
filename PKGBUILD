# Maintainer: Kanehekili (mat dot wegmann at gmail dot com)
pkgname=videocut
pkgver=4.0.0
pkgrel=1
pkgdesc="Fast mp4/matroska/Av1/webm/mp2/mpts lossless Video cutter"
url="https://github.com/kanehekili/VideoCut"
license=('GPL-3.0-or-later')
depends=('python-pyqt6' 'mpv' 'ffmpeg>=2:6.0' 'python-pillow')
arch=('x86_64')
source=(https://github.com/kanehekili/VideoCut/releases/download/4.0.0/videocut4.0.0.tar)
sha256sums=(79039d792098ef0e1cf6c078b519fe5bb9bd85286f12982690c08a02bdd34453)

build() {
  CC=gcc make -C "${pkgname}"
}

package() {
  make -C "${pkgname}" install DESTDIR="${pkgdir}"
  make -C "${pkgname}" clean
}
