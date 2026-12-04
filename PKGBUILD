# Maintainer: James H <james@jamesmcmahon.co.uk>
pkgname=linear-electron
pkgver=0.2.2
pkgrel=1
pkgdesc='Unofficial Linear desktop app (linear-electron)'
arch=('x86_64' 'aarch64')
url='https://github.com/hughesjs/linear-electron'
license=('MIT' 'LicenseRef-Linear-Brand')
conflicts=(linear-electron-git linear-electron-bin linear-electron-appimage )
options=('!strip' '!debug')
depends=('electron44' 'xdg-utils')
makedepends=('jq')
source=(https://github.com/hughesjs/linear-electron/releases/download/v0.2.2/linear-electron-0.2.2.tar.gz)
sha256sums=(e909bb20de314247e9faef402c29fe13fd6e8cfeebfe23424e0cabd3e00431ff)

package() {
  cd "linear-electron-$pkgver"
  bash scripts/stage-app.sh "$pkgdir/usr/lib/linear-electron" "$pkgver"
  install -Dm755 packaging/linear-electron-system "$pkgdir/usr/bin/linear-electron"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 packaging/linear-electron.desktop "$pkgdir/usr/share/applications/linear-electron.desktop"
  install -Dm644 packaging/linear-electron.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/linear-electron.png"
  install -Dm644 packaging/LINEAR-BRAND-NOTICE "$pkgdir/usr/share/licenses/$pkgname/LINEAR-BRAND-NOTICE"
}
