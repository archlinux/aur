# Maintainer: Chris <goabonga@pm.me>

pkgname=buspirate-gpd
pkgver=0.2.0
pkgrel=1
pkgdesc='Terminal interface for the Bus Pirate v3.6: a daemon that holds the device and its client'
arch=('x86_64')
url='https://github.com/goabonga/buspirate-gpd'
license=('MIT')
depends=('ctui>=0.2.0' 'ncurses' 'json-c' 'glibc' 'libgcc' 'libstdc++')
makedepends=('pkgconf' 'toml11')
checkdepends=('python')
optdepends=('ttf-nerd-fonts-symbols: Powerline glyphs of the tab and status bars')
options=('!debug')
install=buspirate-gpd.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('272570ec62f12cec897e906925b066d5903cbe3b4bfa6ba9f72c09398f46496f')

build() {
  cd "$pkgname-$pkgver"
  # WERROR=: a newer compiler must not fail the package on a warning.
  make WERROR= PREFIX=/usr
}

check() {
  cd "$pkgname-$pkgver"
  # The sanitizers are a development option of upstream.
  make WERROR= SANITIZE= PREFIX=/usr test
}

package() {
  cd "$pkgname-$pkgver"
  # Installs the programs, the unit, the system user, the manual pages, the
  # example configurations and the license. The service gets the group of
  # the serial ports of Arch Linux, uucp, which is the default.
  make WERROR= install DESTDIR="$pkgdir" PREFIX=/usr
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
