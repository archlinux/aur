# Maintainer: James H <james@jamesmcmahon.co.uk>
pkgname=linear-electron-appimage
pkgver=0.2.2
pkgrel=1
pkgdesc='Unofficial Linear desktop app (linear-electron-appimage)'
arch=('x86_64' 'aarch64')
url='https://github.com/hughesjs/linear-electron'
license=('MIT' 'LicenseRef-Linear-Brand' 'LicenseRef-Electron-Chromium')
provides=("linear-electron=$pkgver")
conflicts=(linear-electron linear-electron-git linear-electron-bin )
options=('!strip' '!debug')
depends=('gtk3' 'nss' 'alsa-lib' 'libxss' 'libxtst' 'libxrandr' 'libxkbcommon' 'libdrm' 'mesa' 'libnotify' 'xdg-utils' 'fuse3')
source_x86_64=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.2/linear-electron-x86_64-v0.2.2.AppImage)
sha256sums_x86_64=(ca4eab85fcc7e432624b5fb9998c0cc2df020ed177069d0182e0b7b6628c6541)
source_aarch64=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.2/linear-electron-aarch64-v0.2.2.AppImage)
sha256sums_aarch64=(3d853bc960a66240eab5b53ec6f2705636e904a33893dbc91bf7f62e3205f9aa)
source=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.2/linear-electron-0.2.2.tar.gz)
sha256sums=(e909bb20de314247e9faef402c29fe13fd6e8cfeebfe23424e0cabd3e00431ff)
noextract=('linear-electron-x86_64-v0.2.2.AppImage' 'linear-electron-aarch64-v0.2.2.AppImage')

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
