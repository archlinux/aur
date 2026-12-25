pkgname=agent-deck-bin
pkgver=1.16.48
pkgrel=1
pkgdesc="Terminal session manager for AI coding agents"
arch=(x86_64 aarch64)
url="https://github.com/asheshgoplani/agent-deck"
license=(MIT)

depends=("tmux" "glibc")
options=(!strip !debug)
conflicts=("agent-deck")
provides=(agent-deck)
source_x86_64=("${url}/releases/download/v${pkgver}/agent-deck_${pkgver}_linux_amd64.tar.gz")
sha256sums_x86_64=('7e104a51175ca2b2ded890e1d71e3ec507617bf88b3f93bfc047de9f7b3081be')
source_aarch64=("${url}/releases/download/v${pkgver}/agent-deck_${pkgver}_linux_arm64.tar.gz")
sha256sums_aarch64=('3e0fa4767967fc70ed059a6176b70acfee6fda6301332918f83b8dd5155f395c')


package() {
    install -Dm755 "agent-deck" "${pkgdir}/usr/bin/agent-deck"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}