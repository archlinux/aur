# Maintainer: Chris <goabonga@pm.me>

pkgname=nfc-gpd
pkgver=0.2.0
pkgrel=1
pkgdesc='Terminal view of the NFC readers and of the tags put on them: a PC/SC daemon and its client'
arch=('x86_64')
url='https://github.com/goabonga/nfc-gpd'
license=('MIT')
depends=('ctui>=0.2.0' 'ncurses' 'json-c' 'pcsclite' 'glibc' 'libgcc' 'libstdc++')
makedepends=('pkgconf' 'toml11')
checkdepends=('python')
optdepends=('ccid: driver of the USB CCID readers, for pcscd'
            'acsccid: driver of the ACS readers such as the ACR122U, for pcscd'
            'ttf-nerd-fonts-symbols: Powerline glyphs of the tab and status bars')
conflicts=('tlp')
options=('!debug')
install=nfc-gpd.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('38f3eaaa13cc79fb911d706e86d2915e949f352d760e61030cdb20bf7ebcf2cd')

build() {
  cd "$pkgname-$pkgver"
  # WERROR=: a newer compiler must not fail the package on a warning.
  make WERROR= PREFIX=/usr
}

check() {
  cd "$pkgname-$pkgver"
  # The sanitizers are a development option of upstream.
  # The tests run the daemon on a file that stands in for the readers: they
  # reach neither pcscd nor a reader.
  make WERROR= SANITIZE= PREFIX=/usr test
}

package() {
  cd "$pkgname-$pkgver"
  # Installs the programs, the unit, its account, its polkit rule, the manual
  # pages, the example configuration and the license.
  make WERROR= install DESTDIR="$pkgdir" PREFIX=/usr
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
