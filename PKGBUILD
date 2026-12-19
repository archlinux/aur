pkgname=hid-procon2-bin
pkgver=0.1.2
pkgrel=1
pkgdesc="Linux userspace HID driver for the Nintendo Switch 2 Pro Controller (prebuilt binary)"
arch=('x86_64')
url="https://github.com/dalmatheo/hid-procon2"
license=('MIT')
depends=('glibc' 'gcc-libs')
optdepends=('bluez: Bluetooth Low Energy (BLE) controller support')
provides=('hid-procon2')
conflicts=('hid-procon2')
options=('!debug' '!strip')
install=hid-procon2-bin.install
source=("hid-procon2-v$pkgver-x86_64.tar.gz::https://github.com/dalmatheo/hid-procon2/releases/download/v$pkgver/hid-procon2-v$pkgver-x86_64.tar.gz")
sha256sums=('e6ab4516efe1f7962a18d68623c4fff2075bf416a9c721e524fc8486908ef8ab')

package() {
  cd "$srcdir/hid-procon2"
  install -Dm755 "hid-procon2" "$pkgdir/usr/bin/hid-procon2"
  install -Dm644 "udev/99-hid-procon2.rules" "$pkgdir/usr/lib/udev/rules.d/99-hid-procon2.rules"
  install -Dm644 "systemd/hid-procon2.service" "$pkgdir/usr/lib/systemd/system/hid-procon2.service"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/hid-procon2/README.md"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
