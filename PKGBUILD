# Maintainer: Chris <goabonga@pm.me>

pkgname=tasks-gpd
pkgver=0.1.0
pkgrel=1
pkgdesc='Terminal process viewer that sorts, filters and terminates processes'
arch=('x86_64')
url='https://github.com/goabonga/tasks-gpd'
license=('MIT')
depends=('ctui>=0.2.0' 'ncurses' 'json-c' 'util-linux' 'glibc' 'libgcc' 'libstdc++')
makedepends=('pkgconf' 'toml11')
checkdepends=('python')
optdepends=('sudo: terminate the processes of other users with your own password'
            'ttf-nerd-fonts-symbols: glyphs of the interface, replaced by --ascii')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c59ea81a9287a063c61145d2296a6d8bb2532740edcd2290b69675346b63980d')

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
