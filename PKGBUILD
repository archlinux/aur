# Maintainer: WoWo-kun <imamyabunaiya13@gmail.com>
pkgname=fantech-kanata-wg9
pkgver=0.1.0
pkgrel=1
pkgdesc="Linux configurator for the Fantech Kanata Wireless WG9 mouse"
arch=('any')
url="https://github.com/xcvbn13/fantech-kanata-wg9-driver"
license=('MIT')
depends=('python' 'python-pyqt5')
makedepends=('git')
install="$pkgname.install"
source=("$pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

package() {
  local src="$srcdir/$pkgname"
  local libdir="$pkgdir/usr/lib/$pkgname"

  install -d "$libdir"
  install -m644 "$src/probe.py" "$src/wg9gui.py" "$libdir/"

  install -Dm755 "$src/fantech-kanata-wg9" "$pkgdir/usr/bin/fantech-kanata-wg9"
  install -Dm644 "$src/fantech-kanata-wg9.desktop" \
    "$pkgdir/usr/share/applications/fantech-kanata-wg9.desktop"
  install -Dm644 "$src/70-fantech-kanata-wg9.rules" \
    "$pkgdir/usr/lib/udev/rules.d/70-fantech-kanata-wg9.rules"
  install -Dm644 "$src/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
