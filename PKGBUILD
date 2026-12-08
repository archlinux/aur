# Maintainer: ry2x

pkgname=hyprcrop-bin
pkgver=1.0.0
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
            '9fcdad2b8dac53f5768e27ee7df103ea10b2c4b4c09002c7f468039c0e118eee')
sha256sums_x86_64=('b8d8e68934e60978ba631dd81e5fc317d836fc6e0b951ca3e13a550a0c3ead85')

package() {
    install -Dm755 "${srcdir}/hyprcrop-${pkgver}" "${pkgdir}/usr/bin/hyprcrop"
    install -Dm644 "${srcdir}/README-${pkgver}" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
