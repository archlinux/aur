# AUR package for Blue (`blue` on the AUR is an unrelated tool).
# Update with: bin/aur-update <version>
pkgname=blue-messages
pkgver=0.2.33
pkgrel=1
pkgdesc='iMessage, SMS and RCS from your iPhone over Bluetooth (Qt 6 desktop app)'
arch=('x86_64' 'aarch64')
url='https://github.com/maxberggren/blue'
license=('MIT')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'qt6-wayland' 'bluez' 'bluez-obex' 'sqlite')
optdepends=('noto-fonts-emoji: colour emoji in messages')
source=("$pkgname-$pkgver.tar.gz::https://github.com/maxberggren/blue/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('6e11be9da46575237dc06848e97ad3b01ae9d7e37655c89d8b350dddaec7a88d')
install=blue-messages.install

build() {
  cd "blue-$pkgver"
  ./bin/build
}

check() {
  cd "blue-$pkgver"
  ./bin/test
}

package() {
  cd "blue-$pkgver"
  install -Dm755 build/blue-messages "$pkgdir/usr/bin/blue-messages"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 packaging/linux/blue-messages.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/blue-messages.svg"
  install -Dm644 packaging/linux/blue-messages.desktop "$pkgdir/usr/share/applications/blue-messages.desktop"
  install -Dm644 packaging/linux/io.github.maxberggren.Blue.metainfo.xml \
    "$pkgdir/usr/share/metainfo/io.github.maxberggren.Blue.metainfo.xml"
}
