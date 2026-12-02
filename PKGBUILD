# AUR package for Blue (`blue` on the AUR is an unrelated tool).
# Update with: bin/aur-update <version>
pkgname=blue-messages
pkgver=0.2.13
pkgrel=1
pkgdesc='iMessage, SMS and RCS from your iPhone over Bluetooth (Qt 6 desktop app)'
arch=('x86_64' 'aarch64')
url='https://github.com/maxberggren/blue'
license=('MIT')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'qt6-wayland' 'bluez' 'bluez-obex' 'sqlite')
source=("$pkgname-$pkgver.tar.gz::https://github.com/maxberggren/blue/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('5f646f47ae454007b0dec5433ff59f93c5ebec1f05f28c566b994463acc6932d')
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
