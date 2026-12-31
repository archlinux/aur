# Maintainer: Jahroots <jahroots972@gmail.com>
pkgname=hexkit
pkgver=0.3.6
pkgrel=2
pkgdesc="Offline toolbox with 38+ developer utilities"
arch=('x86_64')
url="https://github.com/trinvh/hexkit"
license=('PolyForm-Noncommercial-1.0.0')
depends=(
    'dbus'
    'gtk3'
    'webkit2gtk-4.1'
    'glib2'
    'gstreamer'
    'gst-plugins-base'
    'libsecret'
    'hidapi'
    'hicolor-icon-theme'
)
source=("${pkgname}-${pkgver}.rpm::https://github.com/trinvh/hexkit/releases/download/v${pkgver}/Hexkit-${pkgver}-1.x86_64.rpm"
        "LICENSE-${pkgver}::https://raw.githubusercontent.com/trinvh/hexkit/v${pkgver}/LICENSE")
sha256sums=('217a55fe1e2fb74b9909e6c3a7a4b92c871830a3ec4b74937bcd8690f75b2557'
            '108497a1aebc466a197ebd9c021775bbc0476ff99b14d41497e5e2e0d3f82853')

package() {
    cd "$srcdir"

    install -Dm755 usr/bin/Hexkit     "$pkgdir/usr/bin/Hexkit"
    install -Dm755 usr/bin/hexkit-cli "$pkgdir/usr/bin/hexkit-cli"

    install -Dm644 usr/share/applications/Hexkit.desktop \
        "$pkgdir/usr/share/applications/Hexkit.desktop"

    install -Dm644 usr/share/icons/hicolor/32x32/apps/Hexkit.png \
        "$pkgdir/usr/share/icons/hicolor/32x32/apps/Hexkit.png"
    install -Dm644 usr/share/icons/hicolor/128x128/apps/Hexkit.png \
        "$pkgdir/usr/share/icons/hicolor/128x128/apps/Hexkit.png"
    install -Dm644 "usr/share/icons/hicolor/256x256@2/apps/Hexkit.png" \
        "$pkgdir/usr/share/icons/hicolor/256x256@2/apps/Hexkit.png"

    install -Dm644 "LICENSE-${pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
