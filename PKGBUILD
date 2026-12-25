# SPDX-License-Identifier: GPL-3.0-or-later
# Maintainer: Wunder Wungiel <WunderWungiel@users.noreply.github.com>
pkgname=creative-live-motion
pkgver=0.1.0
pkgrel=1
pkgdesc='Creative WebCam Live! Motion as a normal webcam, with pan and tilt'
arch=('any')
url='https://github.com/WunderWungiel/creative-live-motion'
license=('GPL-3.0-or-later')
depends=('python' 'python-gobject' 'python-pyqt6' 'qt6-multimedia' 'gstreamer'
         'gst-plugins-base' 'gst-plugins-good' 'gst-plugins-bad'
         'v4l2loopback-dkms' 'v4l2loopback-utils' 'systemd')
checkdepends=('dbus')
optdepends=('linux-headers: build v4l2loopback for the linux kernel'
            'linux-lts-headers: build v4l2loopback for the linux-lts kernel'
            'linux-zen-headers: build v4l2loopback for the linux-zen kernel')
install=creative-live-motion.install
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('829f10f537d2edcc07e09d53f4280aaca86f525bee1fe1e89395b75eb7c3bd9f')

check() {
  make -C "$pkgname-$pkgver" check
}

package() {
  make -C "$pkgname-$pkgver" DESTDIR="$pkgdir" install
  install -Dm644 "$pkgname-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}
