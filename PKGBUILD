# Maintainer: rhayannss
pkgname=redragon-m811-linux
pkgver=0.5.4
pkgrel=1
pkgdesc="Native GTK4 configurator for the Redragon Aatrox Pro (M811RGB-PRO) mouse: DPI, buttons, macros, lighting, battery"
arch=('any')
url="https://github.com/rhayannss/redragon-m811-linux"
license=('GPL-3.0-or-later')
depends=('python' 'python-gobject' 'gtk4' 'libadwaita')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('09f67a77ec2b25336c12c3a92dc2f36c010b0ae95e70a966d866a6f873ca6945')

package() {
  cd "$pkgname-$pkgver"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
