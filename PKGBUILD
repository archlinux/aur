# Maintainer: Oguz Kagan Eren <oguzkaganeren@gmail.com>
pkgname=localcast-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="LocalSend-inspired zero-internet Linux (Wayland/PipeWire) to Android TV screen mirroring"
arch=('x86_64')
url="https://github.com/oguzkaganeren/linux-local-cast"
license=('MIT')
provides=('localcast')
conflicts=('localcast')
depends=(
  'gstreamer'
  'gst-plugins-base'
  'gst-plugins-good'
  'gst-plugins-bad'
  'gst-plugins-ugly'
  'gst-plugin-pipewire'
  'xdg-desktop-portal'
  'libpulse'
)
optdepends=(
  'android-tools: Install/update Android TV APK over network via ADB'
  'gst-plugin-va: Hardware VA-API encoding on AMD/Intel GPUs'
)
source=("https://github.com/oguzkaganeren/linux-local-cast/releases/download/v${pkgver}/localcast-v${pkgver}-linux-x86_64.tar.gz")
sha256sums=('c9d6784dd036bf17e4844dcd2e90d9ec7444fc52694bcb04c2d7d8394965bf2d')

package() {
  install -Dm755 "$srcdir/localcast" "$pkgdir/usr/bin/localcast"
  install -Dm644 "$srcdir/localcast.desktop" "$pkgdir/usr/share/applications/localcast.desktop"
}
