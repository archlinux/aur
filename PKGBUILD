# Maintainer: Chris <goabonga@pm.me>

pkgname=bluetooth-gpd
pkgver=0.6.0
pkgrel=1
pkgdesc='Linux Bluetooth manager with a daemon, a terminal interface, SBC audio and an ALSA plugin'
arch=('x86_64')
url='https://github.com/goabonga/bluetooth-gpd'
license=('MIT')
depends=('alsa-lib'
         'ctui'
         'glibc'
         'json-c'
         'libgcc'
         'libstdc++'
         'ncurses'
         'sbc')
makedepends=('pkgconf'
             'toml11')
options=('!debug')
backup=('etc/alsa/conf.d/99-bluetooth.conf')
install=bluetooth-gpd.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('02702e270d64938fbb73cb6bebb58fcca5a6ac880cecee977d04e3ce90b9217e')

build() {
  cd "$pkgname-$pkgver"
  make WERROR= PREFIX=/usr
}

check() {
  cd "$pkgname-$pkgver"
  # -Werror and the sanitizers are development options of upstream: a new compiler
  # warning must not break the package
  make WERROR= SANITIZE= test
}

package() {
  cd "$pkgname-$pkgver"
  make WERROR= DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
