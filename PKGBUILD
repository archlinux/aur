# Maintainer: jaintp
pkgname=flipperui-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="Desktop manager for Flipper Zero: file browser, signal library, app manager, screen mirroring, and DuckyScript editor (binary release)"
arch=('x86_64')
url="https://github.com/fuckmaz/FlipperUI"
license=('PolyForm-Noncommercial-1.0.0')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator')
provides=('flipperui')
conflicts=('flipperui')
options=('!strip')
source=("https://github.com/fuckmaz/FlipperUI/releases/download/v${pkgver}/FlipperUI_${pkgver}_amd64.deb"
        "LICENSE::https://raw.githubusercontent.com/fuckmaz/FlipperUI/v${pkgver}/LICENSE")
sha256sums=('a71f47bf033bc3347a2685c52e545382d86015ff4501c6fc947ef741203547b9'
            '709feaf336782879e0931f0180957ab8d3a7bf66f45db309b3456a310223fcc2')

package() {
    bsdtar -xf "${srcdir}/FlipperUI_${pkgver}_amd64.deb" -C "${srcdir}" data.tar.gz
    bsdtar -xf "${srcdir}/data.tar.gz" -C "${pkgdir}"

    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
