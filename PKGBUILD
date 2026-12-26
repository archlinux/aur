# Maintainer: Sebastian Korotkiewicz <skorotkiewicz@gmail.com>
pkgname=plays-bin
pkgver=0.10.0
pkgrel=1
pkgdesc='Video and audio player that plays many files at once (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/velocityzen/Plays'
license=('MIT')
depends=('alsa-lib' 'gcc-libs' 'glibc' 'libva' 'libvdpau' 'libx11' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'openssl' 'vulkan-icd-loader' 'zlib')
options=(!strip !debug)

_release="$url/releases/download/$pkgver"
source_x86_64=("Plays-$pkgver-linux-x86_64.tar.gz::$_release/Plays-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("Plays-$pkgver-linux-aarch64.tar.gz::$_release/Plays-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('26e883baf417ffa07c92f98f596510704ef90a5d1f0f10289b37c8338a97c45a')
sha256sums_aarch64=('b96e7ef6685da484090400c1acf074f238c865cf263dd6ea78a9f73175e1482b')

package() {
  cd "$srcdir/Plays-$pkgver-linux-$CARCH"

  install -Dm755 plays "$pkgdir/usr/bin/plays"
  install -Dm644 plays.desktop "$pkgdir/usr/share/applications/plays.desktop"
  install -dm755 "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -Dm644 icons/hicolor/scalable/apps/plays.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/plays.svg"
  install -dm755 "$pkgdir/usr/share/icons/hicolor/scalable/mimetypes"
  install -Dm644 icons/hicolor/scalable/mimetypes/*.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/mimetypes/"
}
