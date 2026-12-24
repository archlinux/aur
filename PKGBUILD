# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=android-messages-desktop-bin
pkgver=7.3.0
pkgrel=1
pkgdesc="Android Messages as a cross-platform desktop app"
arch=('x86_64' 'aarch64')
url="https://github.com/OrangeDrangon/android-messages-desktop"
license=('MIT')
depends=(
  'alsa-lib'
  'gtk3'
  'nss'
)
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
source=("LICENSE-upstream::$url/raw/v$pkgver/LICENSE")
source_x86_64=("$url/releases/download/v$pkgver/Android-Messages-v$pkgver-linux-x64.pacman")
source_aarch64=("$url/releases/download/v$pkgver/Android-Messages-v$pkgver-linux-aarch64.pacman")
sha256sums=('3ad8e115711a8eca0050f768179efdca0f978b195a9c4f856a9d805628d3886c')
sha256sums_x86_64=('f908a9857752f71ad3eef87e4f13714d5e96512a4fc812a79e547b1f8f821e4e')
sha256sums_aarch64=('f801433bc33d2b5461a1fe65f846922ce3846cc95390dfa28d75133ce3129e9b')

package() {
  install -d "$pkgdir/opt/"
  cp -a opt/Android\ Messages "$pkgdir/opt/"

  install -Dm644 usr/share/applications/AndroidMessages.desktop -t \
    "$pkgdir/usr/share/applications/"
  install -Dm644 LICENSE-upstream "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  for i in 16 24 32 48 64 128 256 512 1024; do
    install -Dm644 "usr/share/icons/hicolor/${i}x${i}/apps/AndroidMessages.png" -t \
      "$pkgdir/usr/share/icons/hicolor/${i}x${i}/apps/"
  done
}
