# Maintainer: sankity <rifkisani dot rs at gmail dot com>

pkgname=isocast-bin
pkgver=0.0.15
pkgrel=1
pkgdesc='OBS alternative that records every source as its own file (prebuilt binary)'
arch=(x86_64)
url='https://github.com/anomalyco/isocast'
license=(MIT Apache-2.0)
depends=(
  fontconfig
  freetype2
  glib2
  glibc
  gst-plugins-base
  gst-plugins-base-libs
  gstreamer
  gtk4
  libgcc
  libglvnd
  libx11
  libxcursor
  libxi
  libxkbcommon
  libxkbcommon-x11
  libxrandr
  'libopenh264.so=8-64'
  'openh264>=2.6'
  openssl
  vulkan-driver
  vulkan-icd-loader
  wayland
  webkitgtk-6.0
)
optdepends=(
  'gst-libav: H.264/AAC media decoding'
  'gst-plugins-good: VP8/VP9 media decoding'
  'libpipewire>=1.0.5: PipeWire capture and sound playback'
  'pipewire: desktop audio and video capture'
  'xdg-desktop-portal: interactive screen selection'
)
provides=("isocast=$pkgver")
conflicts=(isocast)
options=(!strip !debug)
source=("isocast-$pkgver-linux-x86_64.tar.gz::https://github.com/anomalyco/isocast/releases/download/v$pkgver/isocast-linux-x86_64.tar.gz")
sha256sums=('a11e6e16abab037a82898820b10ca7e7e27a62a95c6fa916468c5e3046fd9873')

package() {
  cd isocast-linux-x86_64
  install -Dm755 -t "$pkgdir/usr/bin" isocast{,d,-ui,-media,-browser,-vst2}
  install -Dm644 -t "$pkgdir/usr/share/applications" dev.isocast.Isocast.desktop
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-{MIT,APACHE}
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" THIRD_PARTY_NOTICES CISCO_H264_LICENSE.txt
  install -d "$pkgdir/usr/share/icons"
  cp -r icons/hicolor "$pkgdir/usr/share/icons/"
}
