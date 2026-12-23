# Maintainer: Akusen <akudesyn@gmail.com>
pkgname=sinestesia
pkgver=1.2.0
pkgrel=1
pkgdesc="Audio visualizer and player for Linux, a Genoma app in Bioma's style"
arch=('any')
url="https://github.com/AkusenArcade/Sinestesia"
license=('MIT')
# genoma cattura l'audio (genoma spectrum, PipeWire) e disegna tutto.
depends=('genoma>=0.1.50' 'hicolor-icon-theme')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('1b014ca41386db74a502e15901976586213fd75d75d16d251e9b3aca36b39753')

package() {
  cd "Sinestesia-$pkgver"
  install -dm755 "$pkgdir/usr/share/sinestesia"
  cp -r genoma/. "$pkgdir/usr/share/sinestesia/"
  install -Dm755 sinestesia                       "$pkgdir/usr/bin/sinestesia"
  install -Dm644 "dev.akusen.sinestesia.desktop" "$pkgdir/usr/share/applications/dev.akusen.sinestesia.desktop"
  install -Dm644 "assets/sinestesia.svg"         "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.akusen.sinestesia.svg"
  install -Dm644 "LICENSE"                        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
