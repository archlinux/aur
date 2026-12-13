# Maintainer: Frikilinux <frikilinux@gmail.com>

pkgname=csaw-bin
_name=${pkgname%-bin}
pkgver=0.13.1
pkgrel=1
pkgdesc="AI context as a dependency for Claude Code and Codex: git-sourced, per-project, locked, audited."
arch=('x86_64')
url="https://github.com/NicholasCullenCooper/csaw"
license=(MIT)
depends=()
optdepends=()
conflicts=(csaw)
source=("${url}/releases/download/v${pkgver}/${_name}_${pkgver}_linux_amd64.tar.gz")
sha256sums=('2fbd4e49e77e405a64de1229ae0d722ad10279ce437c9e1892912fb01a7e0404')

prepare() {
  for shell in bash zsh fish; do
    csaw completion ${shell} > ${shell}_completion
  done
}

package() {
  install -Dm755 ${_name} "${pkgdir}/usr/bin/${_name}"
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${_name}/" LICENSE
  install -Dm644 -t "${pkgdir}/usr/share/doc/${_name}/" README.md
  install -Dm644 bash_completion "${pkgdir}/usr/share/bash-completion/completions/${_name}"
  install -Dm644 zsh_completion "${pkgdir}/usr/share/zsh/site-functions/_${_name}"
  install -Dm644 fish_completion "${pkgdir}/usr/share/fish/vendor_completions.d/${_name}.fish"
}
