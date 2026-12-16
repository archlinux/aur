# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=gnome-shell-extension-nbfc
pkgver=1.0.0
pkgrel=1
pkgdesc="GNOME Shell extension for NBFC-Linux"
arch=('any')
url="https://github.com/nbfc-linux/gnome-shell-extension-nbfc"
depends=('gnome-shell')
license=('GPL-3.0-or-later')
source=("https://github.com/nbfc-linux/${pkgname}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('296f46b2c4e4f13fb9deadc9a50c0d65877d4382eec764d210613ca2222ec6fb')

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  install -Dm644 metadata.json extension.js service.js README.md LICENSE \
    -t "$pkgdir/usr/share/gnome-shell/extensions/nbfc-linux@localhost"
}

# vim:set ts=2 sw=2 et:
