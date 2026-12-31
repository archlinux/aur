# Maintainer: Solti Csongor Péter <csps0@users.noreply.github.com>
pkgname=pala-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="Interaktív terminálos felület (TUI) a Kréta e-napló rendszerhez."
arch=('x86_64')
url="https://github.com/CsPS0/pala"
license=('MIT')
options=('!strip')
provides=('pala' 'folio-cli')
conflicts=('pala' 'folio-cli-bin' 'folio-cli')
replaces=('folio-cli-bin')
source=("pala-linux-${pkgver}::https://github.com/CsPS0/pala/releases/download/v${pkgver}/pala-linux")
sha256sums=('7d82bb1596f309782950c386f887331fe7751f294c722b77af03dd8822732a98')

package() {
    install -Dm755 "${srcdir}/pala-linux-${pkgver}" "${pkgdir}/usr/bin/pala"
}

