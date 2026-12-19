pkgname=hid-procon2
pkgver=0.1.4
pkgrel=1
pkgdesc="Linux userspace HID driver for the Nintendo Switch 2 Pro Controller"
arch=('x86_64')
url="https://github.com/dalmatheo/hid-procon2"
license=('MIT')
depends=('glibc' 'gcc-libs')
makedepends=('cargo')
optdepends=('bluez: Bluetooth Low Energy (BLE) controller support')
provides=('hid-procon2')
conflicts=('hid-procon2-bin')
options=('!debug' '!lto')
install=hid-procon2.install
source=("$pkgname-$pkgver.tar.gz::https://github.com/dalmatheo/hid-procon2/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e88fc4da0eb0c6dbb27ee6875130b4c3f6537a442cd59410414bc76bf75ab819')

prepare() {
  cd "$srcdir/$pkgname-$pkgver"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$srcdir/$pkgname-$pkgver"
  unset RUSTFLAGS
  cargo build --release --frozen -p hid-procon2
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm755 "target/release/hid-procon2" "$pkgdir/usr/bin/hid-procon2"
  install -Dm644 "udev/99-hid-procon2.rules" "$pkgdir/usr/lib/udev/rules.d/99-hid-procon2.rules"
  install -Dm644 "systemd/hid-procon2.service" "$pkgdir/usr/lib/systemd/system/hid-procon2.service"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
