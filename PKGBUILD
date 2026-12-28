# Maintainer: PIWI10 <150927871+PIWI10@users.noreply.github.com>
# Renamed: this package only brings in dionysos-bin and keeps the former command. It can be removed.
pkgname=dionysos-glass-bin
pkgver=2026.12.2
pkgrel=1
pkgdesc="Renamed to dionysos-bin (transitional package, safe to remove)"
arch=('x86_64')
url="https://github.com/PIWI10/dionysos"
license=('GPL-3.0-only')
depends=('dionysos-bin')

package() {
  install -d "$pkgdir/usr/bin"
  ln -s dionysos "$pkgdir/usr/bin/dionysos-glass"
}
