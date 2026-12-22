# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=cinnamon-applet-nbfc
pkgver=1.0.0
pkgrel=1
pkgdesc="Cinnamon applet for NBFC-Linux"
arch=('any')
url="https://github.com/nbfc-linux/cinnamon-applet-nbfc"
depends=('cinnamon')
license=('GPL-3.0-or-later')
source=("https://github.com/nbfc-linux/${pkgname}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('986c59a8ce4f0a17324040c8abb1c389cbe34fd00079ef75633178ae43e36329')

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  install -Dm644 metadata.json applet.js README.md LICENSE \
    -t "$pkgdir/usr/share/cinnamon/applets/nbfc-linux@localhost"
}

# vim:set ts=2 sw=2 et:
