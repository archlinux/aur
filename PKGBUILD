pkgname=agent-deck-bin
pkgver=1.16.46
pkgrel=2
pkgdesc="Terminal session manager for AI coding agents"
arch=(x86_64 aarch64)
url="https://github.com/asheshgoplani/agent-deck"
license=(MIT)

depends=("tmux" "glibc")
options=(!strip !debug)
conflicts=("agent-deck")
provides=(agent-deck)
source_x86_64=("${url}/releases/download/v${pkgver}/agent-deck_${pkgver}_linux_amd64.tar.gz")
sha256sums_x86_64=('c9b1d5ea7525b3ce50301c39c444bbbcf637f66b924fe98de9ec977bdd8cada4')
source_aarch64=("${url}/releases/download/v${pkgver}/agent-deck_${pkgver}_linux_arm64.tar.gz")
sha256sums_aarch64=('4e3a88d11746fc8077e106ecf5ec3da96b96a0f6097b3881f83e2764057716b8')


package() {
    install -Dm755 "agent-deck" "${pkgdir}/usr/bin/agent-deck"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}