# Maintainer: pikq114 <lim@zccu.qzz.io>
pkgname=plasma6-applets-styled-media-panel
pkgver=0.1.3
pkgrel=1
pkgdesc="A KDE Plasma 6 widget that shows synced lyrics and captions with custom colors and text outline."
arch=('any')
url="https://github.com/pikq114/styled-media-panel-plasma"
license=('GPL-2.0-or-later')
depends=('plasma-workspace' 'libplasma' 'kirigami' 'qt6-declarative' 'plasma5support' 'cava' 'qt6-websockets')
makedepends=('git' 'gettext')
source=("git+${url}.git#tag=v${pkgver}")
sha256sums=('SKIP')

package() {
    local _id="io.github.pikq114.styledpanel"
    install -d "$pkgdir/usr/share/plasma/plasmoids/$_id"
    cp -r --no-preserve=ownership "$srcdir/styled-media-panel-plasma/package/." \
        "$pkgdir/usr/share/plasma/plasmoids/$_id/"
    install -Dm644 "$srcdir/styled-media-panel-plasma/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}