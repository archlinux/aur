# Maintainer: blucher <rus.bondarenko2007@gmail.com>
pkgname=kaltvox-style-neo
pkgver=0.1.5
pkgrel=1
pkgdesc='Dark Spotify-inspired UI style (ui.js) for KaltVox'
arch=('any')
url='https://github.com/BlucherSKK/KaltVox'
license=('GPL-3.0-or-later')
depends=('kaltvox')
makedepends=('esbuild')
install=kaltvox-style-neo.install
source=("kaltvox-${pkgver}.tar.gz::https://github.com/BlucherSKK/KaltVox/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('37d7ffbcf5b401c8de5e1006c79521e5d914035d77676c0666ad02feb1951304')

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
