# Maintainer: Ry2X <45420571+ry2x@users.noreply.github.com>

pkgname=par_tui-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="Terminal interface for Arch Linux updates with selective package exclusion"
arch=('x86_64')
url="https://github.com/ry2x/par_tui"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc' 'pacman' 'pacman-contrib' 'paru' 'sudo' 'which')
provides=('par_tui')
conflicts=('par_tui')

source_x86_64=("par_tui-${pkgver}::${url}/releases/download/v${pkgver}/par_tui")
source=("LICENSE-MIT-${pkgver}::${url}/raw/v${pkgver}/LICENSE-MIT"
        "LICENSE-APACHE-${pkgver}::${url}/raw/v${pkgver}/LICENSE-APACHE"
        "README-${pkgver}::${url}/raw/v${pkgver}/README.md")

sha256sums=('8eaab2882db174c9643ea8b64c587a1d69adc9326d8376973610a281d61c1611'
            'cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30'
            '4d2e8a2ef15193d8546f4a165cdbbf1d449f0f817a836695c6cbf9293f952ece')
sha256sums_x86_64=('fd9d773027a5c598dd7dc7c19ad6ec54370797bca12cda9398d790ac9e0104fd')

package() {
    install -Dm755 "${srcdir}/par_tui-${pkgver}" "${pkgdir}/usr/bin/par_tui"
    install -Dm644 "${srcdir}/README-${pkgver}" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 "${srcdir}/LICENSE-MIT-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
    install -Dm644 "${srcdir}/LICENSE-APACHE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
