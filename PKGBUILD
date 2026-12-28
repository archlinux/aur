# Maintainer: Clash Phoenix contributors <noreply@github.com>
# Template: scripts/release/arch-package.sh fills in pkgver and sha256sums.
pkgname=clash-phoenix-bin
pkgver=2.9.0
pkgrel=1
pkgdesc='Native GPUI desktop interface for Mihomo'
arch=('x86_64')
url='https://github.com/luminebitten/clash-phoenix'
license=('GPL-3.0-only')
depends=('fontconfig' 'freetype2' 'glibc' 'gtk3' 'libayatana-appindicator' 'libgcc'
         'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'openssl' 'vulkan-icd-loader'
         'wayland' 'xdg-utils')
provides=("clash-phoenix=$pkgver")
conflicts=('clash-phoenix')
options=('!strip' '!debug')
install=pre-remove.sh
source=("$url/releases/download/v$pkgver/Clash.Phoenix-$pkgver-archlinux-x86_64.tar.gz")
sha256sums=('40ad91bc5a4ab0a24fcb1fe66a1d81a7dbf8fe457a66ef24656ea02be4e87e68')

package() {
  cd "clash-phoenix-$pkgver-x64"

  # Same layout as the deb and rpm: the application finds its helpers beside itself.
  local lib="$pkgdir/usr/lib/clash-phoenix"
  install -Dm755 -t "$lib" clash-phoenix phoenix-mihomo \
    clash-phoenix-service clash-phoenix-service-install clash-phoenix-service-uninstall
  cp -R resources "$lib/"
  install -d "$pkgdir/usr/bin"
  ln -s ../lib/clash-phoenix/clash-phoenix "$pkgdir/usr/bin/clash-phoenix"

  install -Dm644 -t "$pkgdir/usr/share/applications" clash-phoenix.desktop
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" resources/licenses/*
  local icons="$pkgdir/usr/share/icons/hicolor"
  install -Dm644 icons/32x32.png "$icons/32x32/apps/clash-phoenix.png"
  install -Dm644 icons/128x128.png "$icons/128x128/apps/clash-phoenix.png"
  install -Dm644 icons/128x128@2x.png "$icons/256x256/apps/clash-phoenix.png"
}
