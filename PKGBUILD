# Maintainer: PetLucy <https://github.com/PetLucy>

pkgname=lucyhr
pkgver=1.2
pkgrel=1
pkgdesc="Heart rate streaming for VRChat and Discord with Bluetooth, Pulsoid and OSC support"
arch=('any')
url="https://github.com/PetLucy/LucyHR"
license=('GPL-3.0-or-later')

depends=(
    'python'
    'pyside6'
    'python-pyqtgraph'
    'python-bleak'
    'python-osc'
    'python-websockets'
    'python-pypresence'
    'qt6-wayland'
)

optdepends=(
    'bluez: Bluetooth support for Polar H10'
    'bluez-utils: Bluetooth management tools'
)

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('cfc2e9d96e0f049562c8c47b750be778ef9564e3108b790392abdb2a40cb82a8')

prepare() {
    cd "$srcdir/LucyHR-$pkgver"
    sed -i '1{/^#!/!s|^|#!/usr/bin/python\n|;}' lucyhr.py
}

package() {
    cd "$srcdir/LucyHR-$pkgver"

    # Application
    install -Dm755 lucyhr.py \
        "$pkgdir/usr/bin/lucyhr"

    # Runtime icons
    install -Dm644 icons/lucyhr.png \
        "$pkgdir/usr/share/lucyhr/lucyhr.png"

    install -Dm644 icons/lucyhr-tray-active.png \
        "$pkgdir/usr/share/lucyhr/lucyhr-tray-active.png"

    install -Dm644 icons/lucyhr-tray-inactive.png \
        "$pkgdir/usr/share/lucyhr/lucyhr-tray-inactive.png"

    # Desktop entry
    install -Dm644 lucyhr.desktop \
        "$pkgdir/usr/share/applications/lucyhr.desktop"

    # Desktop icon themes
    install -d "$pkgdir/usr/share/icons/hicolor"
    cp -r icons/hicolor/. "$pkgdir/usr/share/icons/hicolor/"

    # Documentation
    install -Dm644 README.md \
        "$pkgdir/usr/share/doc/lucyhr/README.md"

    install -Dm644 LICENSE \
        "$pkgdir/usr/share/licenses/lucyhr/LICENSE"
}
