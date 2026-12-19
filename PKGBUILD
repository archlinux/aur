# Maintainer: Frikilinux <frikilinux@gmail.com>

pkgname=csaw-bin
_name=${pkgname%-bin}
pkgver=0.13.2
pkgrel=1
pkgdesc="AI context as a dependency for Claude Code and Codex: git-sourced, per-project, locked, audited"
arch=('x86_64')
url="https://github.com/NicholasCullenCooper/csaw"
license=(MIT)
depends=()
optdepends=()
conflicts=(csaw)
source=("${url}/releases/download/v${pkgver}/${_name}_${pkgver}_linux_amd64.tar.gz")
sha256sums=('8a3d3c8afc49269cea41a614e9f980bb2185080a8775cc813f1c061ff94a708e')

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
