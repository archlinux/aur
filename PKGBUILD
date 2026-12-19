# Maintainer: Oguz Kagan Eren <oguzkaganeren@gmail.com>
pkgname=localcast-bin
pkgver=2.1.0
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
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
  'vulkan-icd-loader'
  'fontconfig'
)
optdepends=(
  'android-tools: Install/update Android TV APK over network via ADB'
  'gst-plugin-va: Hardware VA-API encoding on AMD/Intel GPUs'
)
source=("https://github.com/oguzkaganeren/linux-local-cast/releases/download/v${pkgver}/localcast-v${pkgver}-linux-x86_64.tar.gz")
sha256sums=('46d9be4c898afa4a15dd4d3f9496e596b7644aadfc66823ab56418a4a195c3de')

package() {
  local root="$srcdir/localcast-v$pkgver"
  if [ ! -d "$root" ]; then
    root="$srcdir"
  fi
  install -Dm755 "$root/localcast" "$pkgdir/usr/bin/localcast"
  install -Dm644 "$root/localcast.desktop" "$pkgdir/usr/share/applications/localcast.desktop"
  if [ -f "$root/localcast.png" ]; then
    install -Dm644 "$root/localcast.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/localcast.png"
  fi
  if [ -f "$root/LICENSE" ]; then
    install -Dm644 "$root/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
}
