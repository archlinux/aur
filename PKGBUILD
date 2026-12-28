# Maintainer: James H <james@jamesmcmahon.co.uk>
pkgname=linear-electron-appimage
pkgver=0.2.3
pkgrel=1
pkgdesc='Unofficial Linear desktop app (linear-electron-appimage)'
arch=('x86_64' 'aarch64')
url='https://github.com/hughesjs/linear-electron'
license=('MIT' 'LicenseRef-Linear-Brand' 'LicenseRef-Electron-Chromium')
provides=("linear-electron=$pkgver")
conflicts=(linear-electron linear-electron-git linear-electron-bin )
options=('!strip' '!debug')
depends=('gtk3' 'nss' 'alsa-lib' 'libxss' 'libxtst' 'libxrandr' 'libxkbcommon' 'libdrm' 'mesa' 'libnotify' 'xdg-utils' 'fuse3')
source_x86_64=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.3/linear-electron-x86_64-v0.2.3.AppImage)
sha256sums_x86_64=(d63b08b3f3a7ec5f068f2da0bbe5c264bdb0ed41fb019ccf6251d1d34c739c88)
source_aarch64=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.3/linear-electron-aarch64-v0.2.3.AppImage)
sha256sums_aarch64=(058b7c2dd713104875e020b29e4b71c66c245dad6be8f970c087d985d2b89719)
source=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.3/linear-electron-0.2.3.tar.gz)
sha256sums=(59521a37cc729b64abe5979e89e29e3fd384e80d7491a2519346aadcb893c7c9)
noextract=('linear-electron-x86_64-v0.2.3.AppImage' 'linear-electron-aarch64-v0.2.3.AppImage')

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
