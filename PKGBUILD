# Maintainer: Akusen <akudesyn@gmail.com>
pkgname=meristema
pkgver=1.0.3
pkgrel=2
pkgdesc="Calculator for Linux, a Genoma app in Bioma's style: sums, units and currencies on a tape"
arch=('any')
url="https://github.com/AkusenArcade/Meristema"
license=('MIT')
# genoma draws the window; qalc (libqalculate) works the sums out.
depends=('genoma>=0.1.65' 'genoma<2' 'libqalculate' 'hicolor-icon-theme')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3a56f013befba9fc7fcd3cda717d27ea52c00320d6cfe253066c1da4a00381e6')

package() {
  cd "Meristema-$pkgver"
  install -dm755 "$pkgdir/usr/share/meristema"
  cp -r genoma/. "$pkgdir/usr/share/meristema/"
  install -Dm755 meristema                       "$pkgdir/usr/bin/meristema"
  install -Dm644 dev.akusen.meristema.desktop    "$pkgdir/usr/share/applications/dev.akusen.meristema.desktop"
  install -Dm644 assets/meristema.svg            "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.akusen.meristema.svg"
  install -Dm644 LICENSE                         "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
