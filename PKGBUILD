# Maintainer: blucher <rus.bondarenko2007@gmail.com>
pkgname=kaltvox-style-neo
pkgver=0.1.6
pkgrel=1
pkgdesc='Dark Spotify-inspired UI style (ui.js) for KaltVox'
arch=('any')
url='https://github.com/BlucherSKK/KaltVox'
license=('GPL-3.0-or-later')
depends=('kaltvox')
makedepends=('esbuild')
install=kaltvox-style-neo.install
source=("kaltvox-${pkgver}.tar.gz::https://github.com/BlucherSKK/KaltVox/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('bf063162f4e976b98725a76132a8f62105d738b345369d8fd68c1df07e01a4f4')

build() {
    cd "KaltVox-${pkgver}"
    ./scripts/build-ui.sh --neo
}

package() {
    cd "KaltVox-${pkgver}"
    install -Dm644 "ui-neo/dist/ui.js" "${pkgdir}/usr/share/kaltvox/styles/neo/ui.js"
    install -Dm755 "packaging/aur/kaltvox-style-neo/apply-style-neo.sh" "${pkgdir}/usr/bin/kaltvox-style-neo"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
