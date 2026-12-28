# Maintainer: James H <james@jamesmcmahon.co.uk>
pkgname=linear-electron-appimage
pkgver=0.2.4
pkgrel=1
pkgdesc='Unofficial Linear desktop app (linear-electron-appimage)'
arch=('x86_64' 'aarch64')
url='https://github.com/hughesjs/linear-electron'
license=('MIT' 'LicenseRef-Linear-Brand' 'LicenseRef-Electron-Chromium')
provides=("linear-electron=$pkgver")
conflicts=(linear-electron linear-electron-git linear-electron-bin )
options=('!strip' '!debug')
depends=('gtk3' 'nss' 'alsa-lib' 'libxss' 'libxtst' 'libxrandr' 'libxkbcommon' 'libdrm' 'mesa' 'libnotify' 'xdg-utils' 'fuse3')
source_x86_64=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.4/linear-electron-x86_64-v0.2.4.AppImage)
sha256sums_x86_64=(4240fc5a7e2b3c8e08f45a87b5a577baa9b93aa47131d656000b25de476ab75b)
source_aarch64=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.4/linear-electron-aarch64-v0.2.4.AppImage)
sha256sums_aarch64=(c669407cadc2eee342119fd5ee1a23460260af96fe71572b780976dcc263321e)
source=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.4/linear-electron-0.2.4.tar.gz)
sha256sums=(80f1a96f83b68681acd542dda60190def2dee8f66115e8571b18b00f42f22c1e)
noextract=('linear-electron-x86_64-v0.2.4.AppImage' 'linear-electron-aarch64-v0.2.4.AppImage')

package() {
  install -Dm755 "linear-electron-$CARCH-v$pkgver.AppImage" "$pkgdir/opt/linear-electron/linear-electron.AppImage"
  cd "linear-electron-$pkgver"
  install -Dm755 packaging/linear-electron-appimage "$pkgdir/usr/bin/linear-electron"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 packaging/linear-electron.desktop "$pkgdir/usr/share/applications/linear-electron.desktop"
  install -Dm644 packaging/linear-electron.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/linear-electron.png"
  install -Dm644 packaging/LINEAR-BRAND-NOTICE "$pkgdir/usr/share/licenses/$pkgname/LINEAR-BRAND-NOTICE"
}
