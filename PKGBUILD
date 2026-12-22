# Maintainer: DBeidachazi

pkgname=liblhdcv5
pkgver=0.2
pkgrel=1
pkgdesc="LHDC v5 Bluetooth encoder library"
url="https://github.com/DBeidachazi/liblhdcv5"
arch=(x86_64)
license=(Apache-2.0 BSD-3-Clause MIT Unicode-3.0)
depends=(glibc libgcc)
makedepends=(git rust)
provides=(liblhdcv5.so)
source=("git+$url#tag=v$pkgver")
b2sums=('e463ecbffbcfdf90a0b6ed5eb76aeff197fd23369bb9ca04fa1b9d39909c10c0a026db3ee7f140eed19b8a8a52f0354fd51ac76014048f4c6a3fc286b777103e')

prepare() {
  cd "$pkgname"
  cargo fetch --locked
}

build() {
  cd "$pkgname"
  make CARGOFLAGS=--frozen
}

check() {
  cd "$pkgname"
  make CARGOFLAGS=--frozen check
}

package() {
  cd "$pkgname"
  make CARGOFLAGS=--frozen DESTDIR="$pkgdir" install
}
