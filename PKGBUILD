# Maintainer: Lumina Nao <luminanao at duck.com>
pkgname=freeclaw-plasma
pkgver=1
pkgrel=1
pkgdesc="KDE Plasma widget for FreeClaw: start, stop and talk"
arch=(any)
url="https://codeberg.org/LuminaNAO/freeclaw-plasma"
license=(MIT)
depends=(plasma-workspace plasma5support)
optdepends=('freeclaw: the gateway this widget controls (40 or later)')
makedepends=(git)
source=(git+https://codeberg.org/LuminaNAO/freeclaw-plasma.git#tag="v${pkgver}")
sha256sums=(SKIP)

package() {
    cd "${pkgname}"
    make DESTDIR="${pkgdir}" install
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
