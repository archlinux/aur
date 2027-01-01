# Maintainer: GerStavros <contact@gerstavros.com>
pkgname=agents-chat-list-manager-cli-bin
pkgver=1.0.3
pkgrel=1
pkgdesc="CLI/TUI to browse, search, rename and export AI coding agent conversations"
arch=('x86_64')
url="https://github.com/gerstavros/agents-chat-list-manager-cli"
license=('GPL-3.0-or-later')
depends=('zstd')
provides=('agents-chat-list-manager-cli')
conflicts=('agents-chat-list-manager-cli')
options=('!strip')
source_x86_64=("chatlistctl-${pkgver}::https://github.com/gerstavros/agents-chat-list-manager-cli/releases/download/v1.0.3/chatlistctl"
               "GPL-3.0-or-later.txt")
sha256sums_x86_64=('169c549be5c3067d3ceb9ad789859d164ca9aa186bafb36def5e8ce62e48f3bb' '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')

package() {
    install -Dm755 "${srcdir}/chatlistctl-${pkgver}" "${pkgdir}/usr/bin/chatlistctl"
    install -Dm644 "${srcdir}/GPL-3.0-or-later.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
