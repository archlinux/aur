# Maintainer: Chris <goabonga@pm.me>

pkgname=gps-gpd
pkgver=0.2.0
pkgrel=1
pkgdesc='Terminal map of the position of a GPS receiver: a daemon reading it and its client'
arch=('x86_64')
url='https://github.com/goabonga/gps-gpd'
license=('MIT')
depends=('ctui>=0.2.0' 'ncurses' 'json-c' 'glibc' 'libgcc' 'libstdc++')
makedepends=('pkgconf' 'toml11')
checkdepends=('python')
conflicts=('gpsd')
options=('!debug')
install=gps-gpd.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c9b67fd4ed3ca66598d1dd0da174e2a26c14e472c31533c7411ed367c4bdae7c')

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
  # example configuration and the license.
  make WERROR= install DESTDIR="$pkgdir" PREFIX=/usr
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
