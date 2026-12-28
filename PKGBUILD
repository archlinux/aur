# Maintainer: James H <james@jamesmcmahon.co.uk>
pkgname=linear-electron-bin
pkgver=0.2.3
pkgrel=1
pkgdesc='Unofficial Linear desktop app (linear-electron-bin)'
arch=('x86_64' 'aarch64')
url='https://github.com/hughesjs/linear-electron'
license=('MIT' 'LicenseRef-Linear-Brand' 'LicenseRef-Electron-Chromium')
provides=("linear-electron=$pkgver")
conflicts=(linear-electron linear-electron-git linear-electron-appimage )
options=('!strip' '!debug')
depends=('gtk3' 'nss' 'alsa-lib' 'libxss' 'libxtst' 'libxrandr' 'libxkbcommon' 'libdrm' 'mesa' 'libnotify' 'xdg-utils')
source_x86_64=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.3/linear-electron-x64-v0.2.3.tar.gz)
sha256sums_x86_64=(4d935746ed437de59acb1039e96b2c09eea106de9b2114a54e804dfa7127157b)
source_aarch64=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.3/linear-electron-arm64-v0.2.3.tar.gz)
sha256sums_aarch64=(ed62ae0767c1e6cd29c351efd96e0ef71880ccc11390b17f6ad30ec6b1bc8160)

package() {
  local bundle_arch=x64
  [[ "$CARCH" = aarch64 ]] && bundle_arch=arm64
  cd "linear-electron-$bundle_arch-v$pkgver"
  install -dm755 "$pkgdir/opt/linear-electron"
  cp -a --no-preserve=ownership . "$pkgdir/opt/linear-electron/"
  chmod 4755 "$pkgdir/opt/linear-electron/chrome-sandbox"
  install -Dm755 packaging/linear-electron "$pkgdir/usr/bin/linear-electron"
  for notice in LICENSE LICENSE.electron LICENSES.chromium.html; do
    install -Dm644 "$notice" "$pkgdir/usr/share/licenses/$pkgname/$notice"
  done
  install -Dm644 packaging/linear-electron.desktop "$pkgdir/usr/share/applications/linear-electron.desktop"
  install -Dm644 packaging/linear-electron.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/linear-electron.png"
  install -Dm644 packaging/LINEAR-BRAND-NOTICE "$pkgdir/usr/share/licenses/$pkgname/LINEAR-BRAND-NOTICE"
}
