# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=swarmy-bin
pkgver=0.2.16
pkgrel=1
pkgdesc="Live dashboard for Claude Code, Codex and Antigravity agents"
arch=('x86_64' 'aarch64')
url="https://github.com/koorchik/swarmy"
license=('MIT OR Apache-2.0')
optdepends=('tmux: jump to the pane of an agent')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/swarmy-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/swarmy-${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('0724fd37ae0c41ef103abbe22a119fe16c3fbdc5ba6ce790c5085f60f8c60f0a')
sha256sums_aarch64=('7a52afaaa6df4a4310f735aff396428f1cc8504c0b75d4ab0566d4c7d57024c3')

package() {
  cd "swarmy-${pkgver}-${CARCH}-unknown-linux-musl"
  install -Dm755 "swarmy" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "completions/swarmy.bash" "${pkgdir}/usr/share/bash-completion/completions/swarmy"
  install -Dm644 "completions/_swarmy" -t "${pkgdir}/usr/share/zsh/site-functions"
  install -Dm644 "completions/swarmy.fish" -t "${pkgdir}/usr/share/fish/vendor_completions.d"
  install -Dm644 "man/swarmy.1" -t "${pkgdir}/usr/share/man/man1"
}
