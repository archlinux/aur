# Maintainer: Nathan Chere <aur@nathanchere.com.au>
pkgbase=ttf-quanta-strike
pkgname=('ttf-quanta-strike' 'ttf-quanta-strike-extra')
pkgver=0.6.4
pkgrel=1
pkgdesc="Quanta Strike pixel font at 12 pixels, in proportional and monospace faces"
arch=('any')
url="https://github.com/dithernaut/quanta-strike"
license=('OFL-1.1-no-RFN')
source=("${pkgbase}-${pkgver}.zip::${url}/releases/download/v${pkgver}/quanta-strike.zip")
sha256sums=('c0a1ba656e2ee248151a2993dc3fa0f85ffb82a5ecd701d8b755d894ef89c2a0')

package_ttf-quanta-strike() {
    cd "${srcdir}/quanta-strike/ttf"
    install -Dm644 -t "${pkgdir}/usr/share/fonts/${pkgname}" */*-12-*.ttf
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" quanta-strike/OFL.txt
}

package_ttf-quanta-strike-extra() {
    pkgdesc="Alternate pixel sizes for Quanta Strike and Quanta Strike Mono"
    depends=('ttf-quanta-strike')

    cd "${srcdir}/quanta-strike/ttf"
    install -Dm644 -t "${pkgdir}/usr/share/fonts/${pkgname}" */*-{6,10,14,16,18,20,32}-*.ttf
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" quanta-strike/OFL.txt
}
