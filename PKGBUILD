# Maintainer: rhayannss
pkgname=redragon-m811-linux
pkgver=0.5.5
pkgrel=1
pkgdesc="Native GTK4 configurator for the Redragon Aatrox Pro (M811RGB-PRO) mouse: DPI, buttons, macros, lighting, battery"
arch=('any')
url="https://github.com/rhayannss/redragon-m811-linux"
license=('GPL-3.0-or-later')
depends=('python' 'python-gobject' 'gtk4' 'libadwaita')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('48c97e082cfa4169cf0cb7068fe22da613afa9b0062a6a0ce10c5c50f85fc0bf')

package() {
  cd "$pkgname-$pkgver"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
