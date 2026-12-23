# Maintainer: DBeidachazi

pkgname=liblhdcv5
pkgver=0.2.1
pkgrel=1
pkgdesc="LHDC v5 Bluetooth encoder library"
url="https://github.com/DBeidachazi/liblhdcv5"
arch=(x86_64)
license=(Apache-2.0 BSD-3-Clause MIT Unicode-3.0)
depends=(glibc libgcc)
makedepends=(git rust)
provides=(liblhdcv5.so)
source=("git+$url#tag=v$pkgver")
b2sums=('5a4061d0d5fb36f1e395cc94bf4f806017d43fbfaafb1903f99c7af49236b6b3d57267fc5b3a1f7328a7f888cf92c7411a6b4dcbb33bf48dabab1c931e7dd8e2')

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
