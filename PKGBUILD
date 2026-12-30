# Maintainer: Guru <anjanaya@gmail.com>
pkgname=dardo-bin
pkgver=0.5.10
pkgrel=1
pkgdesc="Computer-use agent that carries out typed tasks with your mouse and keyboard, via Claude Code or a model of your own"
arch=('x86_64')
url="https://heydardo.com"
license=('MIT')
depends=('libpipewire' 'at-spi2-core' 'gcc-libs' 'glibc' 'hicolor-icon-theme')
optdepends=('claude-code: default model provider')
provides=('dardo')
conflicts=('dardo')
options=('!debug')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/manurueda/dardo/releases/download/v${pkgver}/Dardo-for-Linux.tar.gz"
        "dardo-${pkgver}.svg::https://raw.githubusercontent.com/manurueda/dardo/v${pkgver}/linux/packaging/dardo.svg")
sha256sums=('eaafc048b6937aff584aab453f5873e0b2053d358a23004455cc62e0c55b863d'
            '332329890c762c592ecc1a08f748246cf9fd8534147a397a0131e41025cc9318')

package() {
    cd "${srcdir}/Dardo-for-Linux"
    install -Dm755 dardo "${pkgdir}/usr/bin/dardo"
    install -Dm644 ai.dardo.app.desktop "${pkgdir}/usr/share/applications/ai.dardo.app.desktop"
    install -Dm644 "${srcdir}/dardo-${pkgver}.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/dardo.svg"
    install -Dm644 README.txt "${pkgdir}/usr/share/doc/dardo/README.txt"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
