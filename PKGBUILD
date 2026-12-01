# Maintainer: James H <james@jamesmcmahon.co.uk>
pkgname=linear-electron-appimage
pkgver=0.2.1
pkgrel=1
pkgdesc='Unofficial Linear desktop app (linear-electron-appimage)'
arch=('x86_64' 'aarch64')
url='https://github.com/hughesjs/linear-electron'
license=('MIT' 'LicenseRef-Linear-Brand' 'LicenseRef-Electron-Chromium')
provides=("linear-electron=$pkgver")
conflicts=(linear-electron linear-electron-git linear-electron-bin )
options=('!strip' '!debug')
depends=('gtk3' 'nss' 'alsa-lib' 'libxss' 'libxtst' 'libxrandr' 'libxkbcommon' 'libdrm' 'mesa' 'libnotify' 'xdg-utils' 'fuse3')
source_x86_64=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.1/linear-electron-x86_64-v0.2.1.AppImage)
sha256sums_x86_64=(c5e02be26fe17cfd413cea09b4f8daa64004ae77ae321c502a9b4a992b52c235)
source_aarch64=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.1/linear-electron-aarch64-v0.2.1.AppImage)
sha256sums_aarch64=(29c0645046c97526297e50a08390f707e45c4d9021b6eba7cb5587c8dcabdf3a)
source=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.1/linear-electron-0.2.1.tar.gz)
sha256sums=(890ca8b21c69a6f5258d78f543a130d981cf6fc15feb035d19a1fbd1f737a287)
noextract=('linear-electron-x86_64-v0.2.1.AppImage' 'linear-electron-aarch64-v0.2.1.AppImage')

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
