# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=gnome-shell-extension-nbfc
pkgver=1.1.0
pkgrel=1
pkgdesc="GNOME Shell extension for NBFC-Linux"
arch=('any')
url="https://github.com/nbfc-linux/gnome-shell-extension-nbfc"
depends=('gnome-shell')
license=('GPL-3.0-or-later')
source=("$pkgname-$pkgver.tar.gz::https://github.com/nbfc-linux/${pkgname}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('4a702cc8165d00b5dc906f2abaf69f2e1e23ecf299b23424405bca0204a7c1f3')

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  install -Dm644 metadata.json extension.js service.js README.md LICENSE \
    -t "$pkgdir/usr/share/gnome-shell/extensions/nbfc-linux@localhost"
}

# vim:set ts=2 sw=2 et:
