# Maintainer: Hemish <contact@hemish.net>

pkgname=opengrind-bin
pkgver=0.1.0rc.1.1
pkgrel=1
pkgdesc="Unofficial FLOSS Grindr client"
arch=('x86_64')
url="https://opengrind.org"
license=('MIT')
depends=('gtk3' 'libsoup3' 'librsvg' 'gstreamer' 'webkit2gtk-4.1')
optdepends=(
    'libayatana-appindicator: system tray integration'
    'gst-plugins-good: additional media support'
    'gst-libav: additional media codecs'
)
provides=('open-grind')
conflicts=('open-grind')
options=('!strip')
_tag="v0.1.0-rc.1.1"
source=(
    "open-grind-${_tag}-linux-x86_64.deb::https://git.opengrind.org/open-grind/open-grind/releases/download/${_tag}/open-grind-${_tag}-linux-x86_64.deb"
    "LICENSE::https://git.opengrind.org/open-grind/open-grind/raw/tag/${_tag}/LICENSE"
)
sha256sums=(
    '7e57453683990935ebe03c3af853d23db10df3a1e5aff3254217cd2599c53a42'
    '18b347191b86bde3646ab8c21910f01fda8d3d2caca5ebc8fe402a62f3425f5e'
)

package() {
    bsdtar -xOf "$srcdir/open-grind-${_tag}-linux-x86_64.deb" data.tar.gz |
        bsdtar -xf - -C "$pkgdir"

    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
