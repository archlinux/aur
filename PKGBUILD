# Maintainer: rhayannss
pkgname=redragon-m811-linux
pkgver=0.6.0
pkgrel=1
pkgdesc="Native GTK4 configurator for the Redragon Aatrox Pro (M811RGB-PRO) mouse: DPI, buttons, macros, lighting, battery"
arch=('any')
url="https://github.com/rhayannss/redragon-m811-linux"
license=('GPL-3.0-or-later')
depends=('python' 'python-gobject' 'gtk4' 'libadwaita')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e3064c71e4e3a00f24c1a783d699ce720bf6caf5b412339517cda033ee9a264a')

package() {
  cd "$pkgname-$pkgver"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
