# Maintainer: Sebastian Korotkiewicz <skorotkiewicz@gmail.com>
pkgname=plays-bin
pkgver=0.12.0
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
sha256sums_x86_64=('bf72ac8c1d870baacbcb265f64259969a81f22e51eba1816b6475f6936fbb63b')
sha256sums_aarch64=('693b6364ed3f2a1f5c5a60d1f1859871ea56fb5aacef6e732ad75af44bc8a4b8')

package() {
  cd "$srcdir/Plays-$pkgver-linux-$CARCH"

  install -Dm755 plays "$pkgdir/usr/bin/plays"
  install -Dm644 plays.desktop "$pkgdir/usr/share/applications/plays.desktop"
  install -dm755 "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -Dm644 icons/hicolor/scalable/apps/plays.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/plays.svg"
  install -dm755 "$pkgdir/usr/share/icons/hicolor/scalable/mimetypes"
  install -Dm644 icons/hicolor/scalable/mimetypes/*.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/mimetypes/"
}
