# Maintainer: slatkin@woims.net
pkgname=pinwin
pkgver=0.5.0
pkgrel=1
pkgdesc="Layer-shell app host: runs an app in a panel at one edge of a Wayland output"
arch=('x86_64')
url="https://github.com/slatkin/pinwin"
license=('GPL3')
depends=('fontconfig' 'libxkbcommon')
source=("${pkgname}-${pkgver}-linux-x86_64.tar.gz::https://github.com/slatkin/${pkgname}/releases/download/v${pkgver}/${pkgname}-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('3c87acb5ee89ba761c8742edef2cbd0b7e90ff7e8b0cf1e8012725b4846975bf')

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm755 "pinwin" "${pkgdir}/usr/bin/pinwin"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
