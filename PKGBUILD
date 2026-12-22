# Maintainer: Pei Ding <oaklight at gmx dot com>
pkgname=niri-notify-focus
pkgver=0.2.4
pkgrel=1
pkgdesc="Focus source window on notification click for niri and Umbriel Wayland compositors"
arch=('any')
url="https://github.com/Oaklight/niri-notify-focus"
license=('MIT')
depends=('python' 'python-dbus' 'python-gobject')
optdepends=('niri: niri Wayland compositor' 'umbriel: Umbriel Wayland compositor')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('f3aefeb0b8a5a89006f93056187812ee871a1360e1741d3491fd6598f5c804e4')

package() {
    cd "${pkgname}-${pkgver}"
    make install DESTDIR="${pkgdir}"
}
