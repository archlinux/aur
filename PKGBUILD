# Maintainer: Polis Minus <polisminus2247@tuta.io>
pkgname=regressi-bin
pkgver=1.8.0
pkgrel=2
pkgdesc="Regressi allows you to calculate combined quantities into a function of differential equational."
arch=("x86_64")

url='http://regressi.fr'
makedepends=()
depends=()
license=('none')
sha512sums=(
  '86d4e9b6aaaaa5ae3d7bdd951a0c98c3930b68d3da1fb40c9d64975292fb923ee506b7fa1cd7cf9dd934d945e2cd2f63a0b55fe44cf144bd9bdb00d19f78c10b' 
  'SKIP'
)

source=(http://regressi.fr/zip/RegressiL regressi.desktop)

package() {
  install -D regressi.desktop "$pkgdir/usr/share/applications/regressi.desktop"
  install -D RegressiL "$pkgdir/usr/bin/regressi"
}
