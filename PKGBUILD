# Maintainer: Damian Höster <damian.hoester@posteo.de>

pkgname=ansi
pkgver=4.2.0
pkgrel=1
pkgdesc='ANSI escape codes in pure bash - change text color, position cursor, and more'
arch=(any)
url=https://github.com/fidian/ansi
license=(LicenseRef-MIT-custom)
depends=(bash)
source=($pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz)
sha256sums=(6d5b8a6708edc6961ba30a579ebc1b358eaf480d37d657afbbbbc39e5004fce2)

package() {
  cd $pkgname-$pkgver

  install -Dm755 $pkgname -t "$pkgdir"/usr/bin
  install -Dm644 LICENSE.md "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
  install -Dm644 README.md -t "$pkgdir"/usr/share/doc/$pkgname
}
