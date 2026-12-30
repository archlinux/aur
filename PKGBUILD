# Maintainer: blucher <rus.bondarenko2007@gmail.com>
pkgname=kaltvox-style-neo
pkgver=0.1.4
pkgrel=1
pkgdesc='Dark Spotify-inspired UI style (ui.js) for KaltVox'
arch=('any')
url='https://github.com/BlucherSKK/KaltVox'
license=('GPL-3.0-or-later')
depends=('kaltvox')
makedepends=('esbuild')
install=kaltvox-style-neo.install
source=("kaltvox-${pkgver}.tar.gz::https://github.com/BlucherSKK/KaltVox/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('155c7a7cb86fd48e925fa2ec02b9bd9061ec6b39d0d05eaacc2490c2f900eb31')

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
