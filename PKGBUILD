# Maintainer: Andreas Baumann <mail@andreasbaumann.cc>

pkgname=rivr-git
pkgver=r1409.17e6486
pkgrel=2
pkgdesc='Minimal native compiler, SSA optimizing code generator and C++/Rust-like systems programming language'
arch=('x86_64' 'aarch64')
url='https://github.com/rxrbln/rivr'
license=('GPL-2.0-only')
depends=('libgcc' 'libstdc++' 'glibc')
makedepends=('git')
provides=('rivr')
conflicts=('rivr')
source=('git+https://github.com/rxrbln/rivr.git')
sha256sums=('SKIP')

pkgver() {
  cd rivr
  echo r$(git rev-list --count HEAD).$(git rev-parse --short HEAD)
}

build() {
  cd rivr
  make
}

package() {
  cd rivr

  # rivr finds its standard library via /proc/self/exe as <dir>/lib
  install -Dm755 build/rivr "$pkgdir/usr/lib/rivr/rivr"
  cp -a lib "$pkgdir/usr/lib/rivr/lib"

  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/rivr/rivr "$pkgdir/usr/bin/rivr"

  install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
