# Maintainer: Sebastian Korotkiewicz <skorotkiewicz@gmail.com>
pkgname=plays-bin
pkgver=0.11.0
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
sha256sums_x86_64=('7918f65b3760a90ab4beb936a63313934aca0297988a72291124404602564b3d')
sha256sums_aarch64=('c2f70d3795435e93fa819d5b3bb9e4cce33584367afbfda30b21dfafea4b5ffd')

package() {
  cd "$srcdir/Plays-$pkgver-linux-$CARCH"

  install -Dm755 plays "$pkgdir/usr/bin/plays"
  install -Dm644 plays.desktop "$pkgdir/usr/share/applications/plays.desktop"
  install -dm755 "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -Dm644 icons/hicolor/scalable/apps/plays.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/plays.svg"
  install -dm755 "$pkgdir/usr/share/icons/hicolor/scalable/mimetypes"
  install -Dm644 icons/hicolor/scalable/mimetypes/*.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/mimetypes/"
}
