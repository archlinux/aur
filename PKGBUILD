# Maintainer: Oguz Kagan Eren <oguzkaganeren@gmail.com>
pkgname=localcast-bin
pkgver=1.0.1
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
  'android-tools: Install Android TV APK over network via ADB'
)
source=("https://github.com/oguzkaganeren/linux-local-cast/releases/download/v${pkgver}/localcast-v${pkgver}-linux-x86_64.tar.gz")
sha256sums=('ec0aa00faee9db9bfaf18c813eb2135aacdbe8cf813d473796ed36d8df535028')

package() {
  install -Dm755 "$srcdir/localcast" "$pkgdir/usr/bin/localcast"
  install -Dm644 "$srcdir/localcast.desktop" "$pkgdir/usr/share/applications/localcast.desktop"
}
