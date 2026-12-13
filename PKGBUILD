# Maintainer: workonfire <kolucki62@gmail.com>

_pkgname=Stacks
pkgname=stacks-game
pkgver=1.0.0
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
sha256sums=('32d959ce08342f26f6342d17abab1eaf5d64f2fe5a4f07ce63592a49866a293e')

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
