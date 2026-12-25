pkgname=agent-deck-bin
pkgver=1.16.47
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
sha256sums_x86_64=('fde1788c395d2dd1b62df13518ed7d228245dc209789324c007c0f294d7bef59')
source_aarch64=("${url}/releases/download/v${pkgver}/agent-deck_${pkgver}_linux_arm64.tar.gz")
sha256sums_aarch64=('7c3963186ae40dea010cb97fe7129dcb38a88097ef2063c4ca2ae96a068da02e')


package() {
    install -Dm755 "agent-deck" "${pkgdir}/usr/bin/agent-deck"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}