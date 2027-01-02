# Maintainer: aisuneko icecat <iceneko@protonmail.ch>
pkgname=eez-studio-bin
_pkgname=eezstudio
pkgver=0.30.1
pkgrel=1
pkgdesc="Cross-platform low-code GUI and automation (Prebuilt binary)"
arch=("x86_64")
url="https://github.com/eez-open/studio"
license=('GPL-3.0-only')
options=(!strip)
conflicts=("eez-studio-appimage")
depends=(
    'nss'
    'atkmm'
    'cups'
    'gtk3'
    'alsa-lib'
    'python'
)
makedepends=('rpm-tools')
source=("https://github.com/eez-open/studio/releases/download/v$pkgver/$_pkgname-$pkgver.x86_64.rpm")
sha256sums=("c1033a8168ad6483d4a5ee75c1d90e9e4a71e7c141254650803849cb0f5d314b")
# RPM v6 format workaround
prepare() {
    rpm2archive --nocompression "$srcdir/$_pkgname-$pkgver.x86_64.rpm" | bsdtar -xf - -C "$srcdir"
}
package() {
    pkgname_pretty="EEZ Studio"
    install -d "$pkgdir/opt/$pkgname_pretty"
    cp -Pr --no-preserve=ownership "$srcdir/opt/$pkgname_pretty/" "$pkgdir/opt/"

    install -Dm644 "$srcdir/usr/share/applications/$_pkgname.desktop" \
                 "$pkgdir/usr/share/applications/$_pkgname.desktop"
    install -Dm644 "$srcdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png" \
                 "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"
    install -Dm644 "$srcdir/usr/share/mime/packages/$_pkgname.xml" \
                 "$pkgdir/usr/share/mime/packages/$_pkgname.xml"
}
