# Maintainer: Akusen <akudesyn@gmail.com>
pkgname=filloma
pkgver=1.0.1
pkgrel=1
pkgdesc="PDF viewer for Linux, a Genoma app in Bioma's style: read, find, reorder pages, merge documents"
arch=('any')
url="https://github.com/AkusenArcade/Filloma"
license=('MIT')
# genoma draws and reads the documents (g.pdf); qpdf writes the new ones.
depends=('genoma>=0.1.52' 'qpdf' 'xdg-utils' 'hicolor-icon-theme')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4713e62d2f1d6b0fa69b651f6d11cd48be495d516dd85ee51ecafa8596ed20fa')

package() {
  cd "Filloma-$pkgver"
  install -dm755 "$pkgdir/usr/share/filloma"
  cp -r genoma/. "$pkgdir/usr/share/filloma/"
  install -Dm755 filloma                       "$pkgdir/usr/bin/filloma"
  install -Dm644 dev.akusen.filloma.desktop    "$pkgdir/usr/share/applications/dev.akusen.filloma.desktop"
  install -Dm644 assets/filloma.svg            "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.akusen.filloma.svg"
  install -Dm644 LICENSE                         "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
