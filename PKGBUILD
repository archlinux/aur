# Maintainer: workonfire <kolucki62@gmail.com>

_pkgname=Stacks
pkgname=stacks-game
pkgver=1.1.0
pkgrel=1
pkgdesc="Color-and-number-matching card game for GNOME"
arch=('any')
url="https://github.com/workonfire/Stacks"
license=('GPL-3.0-or-later')
depends=(
    'gtk4'
    'hicolor-icon-theme'
    'libadwaita'
    'python'
    'python-gobject'
    'python-stackslib'
    'python-websockets'
)
makedepends=(
    'gettext'
    'meson'
)
source=("${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('b42a221bc94ce2cf8a2ab04cbc55e1e7fd61ac27e59ed469555387c74f97f17e')

build() {
    arch-meson "$srcdir/${_pkgname}-${pkgver}" build
    meson compile -C build
}

package() {
    meson install -C build --destdir "$pkgdir"
    if [[ -f "$srcdir/${_pkgname}-${pkgver}/LICENSE" ]]; then
        install -Dm644 "$srcdir/${_pkgname}-${pkgver}/LICENSE" \
            "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
    fi
}
