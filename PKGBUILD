# Maintainer: arosario513
pkgname=oxipass-tui-bin
pkgver=1.3.0
pkgrel=1
pkgdesc="A terminal-based password manager"
arch=('x86_64' 'aarch64')
url="https://github.com/arosario513/oxipass-tui"
license=('MIT')
depends=('glibc' 'gcc-libs')
provides=('oxipass-tui')
conflicts=('oxipass-tui')

source=("LICENSE::https://raw.githubusercontent.com/arosario513/oxipass-tui/v${pkgver}/LICENSE")
source_x86_64=("oxipass-tui::https://github.com/arosario513/oxipass-tui/releases/download/v${pkgver}/oxipass-tui-x86_64-unknown-linux-gnu")
source_aarch64=("oxipass-tui::https://github.com/arosario513/oxipass-tui/releases/download/v${pkgver}/oxipass-tui-aarch64-unknown-linux-gnu")
sha256sums=('e1aa170c2892a29d9fb5377cd798b90c773c49d89cd9254fb5e94730cf99380a')
sha256sums_x86_64=('461615ea3706d1b65c5aa2ef978cf01b70cd4f558fa575009fd0c80ca95a8f63')
sha256sums_aarch64=('1cc9b07a62dd16d3c2076ed261c2ed3597872376da9007c087c3a626f3f959d3')

package() {
    install -Dm755 oxipass-tui "${pkgdir}/usr/bin/oxipass-tui"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
