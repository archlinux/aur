# Maintainer: Chris <goabonga@pm.me>

pkgname=logs-gpd
pkgver=0.1.0
pkgrel=1
pkgdesc='Terminal viewer following the systemd journal, filtered by level and text'
arch=('x86_64')
url='https://github.com/goabonga/logs-gpd'
license=('MIT')
depends=('ctui>=0.2.0' 'ncurses' 'json-c' 'systemd-libs' 'glibc' 'libgcc' 'libstdc++')
makedepends=('pkgconf' 'toml11')
checkdepends=('python')
optdepends=('ttf-nerd-fonts-symbols: glyphs of the terminal interface')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('488906c96ab155c9634030a560f5933dde542d898d8ea32d2ec7f5de15454e50')

build() {
  cd "$pkgname-$pkgver"
  # WERROR=: a newer compiler must not fail the package on a warning.
  make WERROR= all
}

check() {
  cd "$pkgname-$pkgver"
  # The sanitizers are a development option of upstream.
  make WERROR= SANITIZE= test
}

package() {
  cd "$pkgname-$pkgver"
  # Installs the program, the manual page, the example configuration and
  # the license.
  make WERROR= install DESTDIR="$pkgdir" PREFIX=/usr
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
