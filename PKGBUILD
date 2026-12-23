# Maintainer: Akusen <akudesyn@gmail.com>
pkgname=meristema
pkgver=1.0.2
pkgrel=1
pkgdesc="Calculator for Linux, a Genoma app in Bioma's style: sums, units and currencies on a tape"
arch=('any')
url="https://github.com/AkusenArcade/Meristema"
license=('MIT')
# genoma draws the window; qalc (libqalculate) works the sums out.
depends=('genoma>=0.1.48' 'libqalculate' 'hicolor-icon-theme')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b01ed43562e300270bcf28a66605b05c8d9de718050eaeaf3aab4494f95bd111')

package() {
  cd "Meristema-$pkgver"
  install -dm755 "$pkgdir/usr/share/meristema"
  cp -r genoma/. "$pkgdir/usr/share/meristema/"
  install -Dm755 meristema                       "$pkgdir/usr/bin/meristema"
  install -Dm644 dev.akusen.meristema.desktop    "$pkgdir/usr/share/applications/dev.akusen.meristema.desktop"
  install -Dm644 assets/meristema.svg            "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.akusen.meristema.svg"
  install -Dm644 LICENSE                         "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
