# Maintainer: Akusen <https://github.com/AkusenArcade>
pkgname=soma-monitor
pkgver=1.0.1
pkgrel=2
pkgdesc="System monitor for Linux, a Genoma app in Bioma's style: applications, services, sensors"
arch=('any')
url="https://github.com/AkusenArcade/Soma"
license=('MIT')
# genoma draws the window and reads the processes (@genoma/processes); systemd
# has the services and their log; polkit asks for the password when what is
# acted on is not the user's.
depends=('genoma>=0.1.65' 'genoma<2' 'systemd' 'polkit' 'coreutils' 'util-linux' 'hicolor-icon-theme')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('04e0f5149fb5db4b2ec0ea72ae38c36025d3a5dead449a8a404ec10d826702a4')

package() {
  cd "Soma-$pkgver"
  install -dm755 "$pkgdir/usr/share/soma"
  cp -r genoma/. "$pkgdir/usr/share/soma/"
  install -Dm755 soma                       "$pkgdir/usr/bin/soma"
  install -Dm644 dev.akusen.soma.desktop    "$pkgdir/usr/share/applications/dev.akusen.soma.desktop"
  install -Dm644 assets/soma.svg            "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.akusen.soma.svg"
  install -Dm644 LICENSE                    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
