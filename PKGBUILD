# Maintainer: ry2x

pkgname=hyprcrop-bin
pkgver=1.1.0
pkgrel=1
pkgdesc="Wayland screenshot tool for Hyprland and MangoWM"
arch=('x86_64')
url="https://github.com/ry2x/hyprcrop"
license=('MIT')
depends=('slurp' 'wl-clipboard' 'libnotify')
optdepends=(
    'hyprland: Hyprland compositor support'
    'mangowm: MangoWM compositor support'
    'xdg-utils: open screenshots from desktop notifications'
)
provides=('hyprcrop')
conflicts=('hyprcrop')


source_x86_64=("hyprcrop-${pkgver}::${url}/releases/download/v${pkgver}/hyprcrop")
source=("LICENSE-${pkgver}::${url}/raw/v${pkgver}/LICENSE"
        "README-${pkgver}::${url}/raw/v${pkgver}/README.md")

sha256sums=('7730947ada4144f1f707fa00247da2dca12e3ef8cb22c9939d42f032595a5e74'
            '2ce62d1370a8a1def02ac9c01d13553ab4c2ffbe91ffff6f5b0d5b8343c4c17b')
sha256sums_x86_64=('d7ffda610d1d9effbafc6c58e67a93b2d5e34ba237e25db180ae272615b29d5f')

package() {
    install -Dm755 "${srcdir}/hyprcrop-${pkgver}" "${pkgdir}/usr/bin/hyprcrop"
    install -Dm644 "${srcdir}/README-${pkgver}" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
