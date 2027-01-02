# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=coddy-agent-bin
pkgver=1.5.79
pkgrel=1
pkgdesc="General-purpose agent with a console TUI and an ACP server"
arch=('x86_64' 'aarch64')
url="https://github.com/coddy-project/coddy-agent"
license=('MIT')
depends=('ca-certificates')
optdepends=('git: work with Git repositories and worktrees'
            'ripgrep: faster file search'
            'tmux: keep console sessions running after the terminal closes'
            'chromium: open the desktop window')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/coddy-project/coddy-agent/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/coddy_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/coddy_${pkgver}_linux_arm64.tar.gz")
sha256sums=('c3e1be9b60cb2797323867b2cc7edd00d68ed96acc0efd6e82138b9af73cccfd')
sha256sums_x86_64=('fd5804ad5d75bfdcf817e7aaa223dd6a9a49d7a94ea2e8f41c5994415d6a7d8c')
sha256sums_aarch64=('c8102f9beeb52347e3c56bafc4dd08274e3e93551742d8824de99ed3d95e3c36')

package() {
  install -Dm755 "coddy" "${pkgdir}/usr/bin/coddy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "coddy.bash" "${pkgdir}/usr/share/bash-completion/completions/coddy"
  install -Dm644 "coddy.zsh" "${pkgdir}/usr/share/zsh/site-functions/_coddy"
  install -Dm644 "coddy.1" -t "${pkgdir}/usr/share/man/man1"
}
