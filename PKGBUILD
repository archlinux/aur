# Maintainer: GerStavros <contact@gerstavros.com>
pkgname=agents-chat-list-manager-bin
pkgver=1.0.3
pkgrel=1
pkgdesc="Desktop GUI to browse, search, rename and export AI coding agent conversations"
arch=('x86_64')
url="https://github.com/gerstavros/agents-chat-list-manager"
license=('GPL-3.0-or-later')
depends=('hicolor-icon-theme' 'zstd')
provides=('agents-chat-list-manager')
conflicts=('agents-chat-list-manager')
options=('!strip')
source_x86_64=("agentchatmanager-${pkgver}::https://github.com/gerstavros/agents-chat-list-manager/releases/download/v1.0.3/agentchatmanager"
               "agents-chat-list-manager.png"
               "GPL-3.0-or-later.txt")
sha256sums_x86_64=('6f73d92d6042ba8756468dc185f58835859275fc32cf0b7913627eff8a24664a' '5ccfadc4c0346721cf08a714009b92311be8a10f3e7db4ed9b893dd6d1b8d7cf' '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')

package() {
    install -Dm755 "${srcdir}/agentchatmanager-${pkgver}" "${pkgdir}/usr/bin/agentchatmanager"
    install -Dm644 "${srcdir}/agents-chat-list-manager.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/agents-chat-list-manager.png"
    install -Dm644 "${srcdir}/GPL-3.0-or-later.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -d "${pkgdir}/usr/share/applications"
    cat > "${pkgdir}/usr/share/applications/agents-chat-list-manager.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=AI Agents Chat List Manager
Comment=Browse, search, rename, copy and export AI coding agent conversations
Exec=agentchatmanager
Icon=agents-chat-list-manager
Terminal=false
Categories=Development;
DESKTOP
}
