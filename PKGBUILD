# Maintainer: Tokyob0t <tokyob0t.business[at]proton.me>

pkgname=xdg-desktop-portal-nautilus
pkgver=1.0
pkgrel=1
pkgdesc='XDG Desktop Portal configuration to use Nautilus as file chooser'
arch=('any')
license=('GPL-3.0-or-later')
depends=('nautilus' 'xdg-desktop-portal')
install=xdg-desktop-portal-nautilus.install
source=('nautilus.portal'
        'xdg-desktop-portal-nautilus.install')
sha256sums=('1de047a54bb20aef5a46f621aeeb6fec3512554b34a110385c39c9ce8c35887b'
            'eb7d12f57db615286cf9178cbe61051ff46313451c686c1650bb74d85c3806bc')


package() {
  install -Dm644 "$srcdir/nautilus.portal" \
    "$pkgdir/usr/share/xdg-desktop-portal/portals/nautilus.portal"
}
