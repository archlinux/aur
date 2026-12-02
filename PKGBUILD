pkgname=textcraft-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Native text editor with CLI and MCP control"
arch=('x86_64')
url='https://github.com/denix666/textcraft'
license=('MIT')

source=("https://github.com/denix666/textcraft/releases/download/v${pkgver}/textcraft_linux_x86_64.tar.gz"
	'textcraft.png'
	'textcraft.desktop')

package() {
    install -Dm755 "${srcdir}/textcraft" "${pkgdir}/usr/bin/textcraft"
    install -Dm755 "${srcdir}/textcraft-cli" "${pkgdir}/usr/bin/textcraft-cli"
    install -Dm644 "${srcdir}/textcraft.desktop" "${pkgdir}/usr/share/applications/textcraft.desktop"
    install -Dm644 "${srcdir}/textcraft.png" "${pkgdir}/usr/share/pixmaps/textcraft.png"
}
sha256sums=('6b0c34bf77f7258da006a6320afd7e8eef6c2915064da12d6d099237dbdd2025'
            '3ae67b6c487b0167e73aed3854be84f672e4f6827050a7afbafba390d20deb9b'
            'ef6397d19062b7c13a62472f6d433ce82dbdbc2b04b61c654980c1ff5bba61b2')
