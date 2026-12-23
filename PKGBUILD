# Maintainer: Akusen <akudesyn@gmail.com>
pkgname=stigma
pkgver=1.0.0
pkgrel=1
pkgdesc="Screenshot editor for Linux, a Genoma app in Bioma's style: arrows, steps, text, blur, redaction, crop"
arch=('any')
url="https://github.com/AkusenArcade/Stigma"
license=('MIT')
# genoma draws the window and writes the picture (g.render); wl-copy keeps a
# copied picture once the window is closed.
depends=('genoma>=0.1.50' 'wl-clipboard' 'hicolor-icon-theme')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('70ea66a8da7c26b17c0ee6015d86eea2e2b6907928136e75129a764fd528aa1d')

package() {
  cd "Stigma-$pkgver"
  install -dm755 "$pkgdir/usr/share/stigma"
  cp -r genoma/. "$pkgdir/usr/share/stigma/"
  install -Dm755 stigma                       "$pkgdir/usr/bin/stigma"
  install -Dm644 dev.akusen.stigma.desktop    "$pkgdir/usr/share/applications/dev.akusen.stigma.desktop"
  install -Dm644 assets/stigma.svg            "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.akusen.stigma.svg"
  install -Dm644 LICENSE                         "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
