pkgname=hid-procon2
pkgver=0.1.2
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
sha256sums=('5464bd6e1d5e6d76ddc11788cc582e1416cfa8d58b32881d772be0c94ec77550')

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
