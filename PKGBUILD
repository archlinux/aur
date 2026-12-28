# Maintainer: kralonur

pkgname=snander-bin
pkgver=1.7.9.3
pkgrel=2
pkgdesc="Serial NOR/NAND/EEPROM programmer for CH341A adapters"
arch=('x86_64')
url="https://github.com/McMCCRU/SNANDer"
license=('GPL-2.0-or-later AND LGPL-2.1-or-later')
provides=("snander=$pkgver")
conflicts=('snander')
options=('!debug' '!strip')

source=("SNANDer-v.$pkgver.tar.gz::$url/archive/refs/tags/v.$pkgver.tar.gz")
sha256sums=('a5715bbdb58c934644b4d29d7fdefd17b142a26c6100bfe4f2a54511d2efaf92')

prepare() {
  cd "SNANDer-v.$pkgver"
  # Allow the active desktop session and headless users in the uucp group.
  sed -i 's/MODE:="0666"/GROUP:="uucp", MODE:="0660", TAG+="uaccess"/' Linux/40-persistent-ch341a.rules
}

package() {
  cd "SNANDer-v.$pkgver"
  install -Dm755 Linux/SNANDer "$pkgdir/usr/bin/snander"
  install -Dm644 Linux/40-persistent-ch341a.rules \
    "$pkgdir/usr/lib/udev/rules.d/40-persistent-ch341a.rules"
  install -Dm644 LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 src/libusb-1.0.27/COPYING \
    "$pkgdir/usr/share/licenses/$pkgname/COPYING.libusb"
}
