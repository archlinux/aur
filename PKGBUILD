# Maintainer: kralonur

pkgname=snander
pkgver=1.7.9.3
pkgrel=2
pkgdesc="Serial NOR/NAND/EEPROM programmer for CH341A adapters"
arch=('x86_64')
url="https://github.com/McMCCRU/SNANDer"
license=('GPL-2.0-or-later')
depends=('glibc' 'libusb')

source=("SNANDer-v.$pkgver.tar.gz::$url/archive/refs/tags/v.$pkgver.tar.gz"
        'system-libusb.patch')
sha256sums=('a5715bbdb58c934644b4d29d7fdefd17b142a26c6100bfe4f2a54511d2efaf92'
            'b83c1deb118a37bf7089cc977d87ac367a5e52ad521bbd91d37500a729140a65')

prepare() {
  cd "SNANDer-v.$pkgver"
  patch -Np1 -i "$srcdir/system-libusb.patch"

  # Allow the active desktop session and headless users in the uucp group.
  sed -i 's/MODE:="0666"/GROUP:="uucp", MODE:="0660", TAG+="uaccess"/' Linux/40-persistent-ch341a.rules
}

build() {
  cd "SNANDer-v.$pkgver/src"
  make
}

package() {
  cd "SNANDer-v.$pkgver"

  install -Dm755 src/SNANDer "$pkgdir/usr/bin/snander"
  install -Dm644 Linux/40-persistent-ch341a.rules \
    "$pkgdir/usr/lib/udev/rules.d/40-persistent-ch341a.rules"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
