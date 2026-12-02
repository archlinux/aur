# Maintainer: Pei Ding <oaklight at gmx dot com>
pkgname=niri-notify-focus
pkgver=0.2.3
pkgrel=2
pkgdesc="Focus source window on notification click for niri and Umbriel Wayland compositors"
arch=('any')
url="https://github.com/Oaklight/niri-notify-focus"
license=('MIT')
depends=('python' 'python-dbus' 'python-gobject')
optdepends=('niri: niri Wayland compositor' 'umbriel: Umbriel Wayland compositor')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('65680ada4fcc3cdbbe27dfc60ce01a51e74ff0d8922c378b416e5a248da452b7')

package() {
    cd "${pkgname}-${pkgver}"
    make install DESTDIR="${pkgdir}"
}
