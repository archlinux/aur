# Maintainer: Akusen <https://github.com/AkusenArcade>
pkgname=soma-monitor
pkgver=1.0.0
pkgrel=1
pkgdesc="System monitor for Linux, a Genoma app in Bioma's style: applications, services, sensors"
arch=('any')
url="https://github.com/AkusenArcade/Soma"
license=('MIT')
# genoma draws the window and reads the processes (@genoma/processes); systemd
# has the services and their log; polkit asks for the password when what is
# acted on is not the user's.
depends=('genoma>=0.1.57' 'systemd' 'polkit' 'coreutils' 'util-linux' 'hicolor-icon-theme')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a53d92f0b88e7e166f89b19c08946e6ccf40419c1c1b1635af45306c0a32b2be')

package() {
  cd "Soma-$pkgver"
  install -dm755 "$pkgdir/usr/share/soma"
  cp -r genoma/. "$pkgdir/usr/share/soma/"
  install -Dm755 soma                       "$pkgdir/usr/bin/soma"
  install -Dm644 dev.akusen.soma.desktop    "$pkgdir/usr/share/applications/dev.akusen.soma.desktop"
  install -Dm644 assets/soma.svg            "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.akusen.soma.svg"
  install -Dm644 LICENSE                    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
