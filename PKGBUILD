# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tiger-cli-bin
pkgver=0.31.0
pkgrel=1
pkgdesc="Command-line interface for Tiger Cloud"
arch=('x86_64' 'aarch64')
url="https://github.com/timescale/tiger-cli"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tiger-cli_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tiger-cli_Linux_arm64.tar.gz")
sha256sums_x86_64=('9f4780483536b7388f19b4415c128d34c8b0ca769e587d7a978e808e10159aa9')
sha256sums_aarch64=('b94134662157ad52d1791eea918ff7bdedff00b6affbf4b4c44859d689eaa062')

package() {
  install -Dm755 "tiger" "${pkgdir}/usr/bin/tiger"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "completions/tiger.bash" "${pkgdir}/usr/share/bash-completion/completions/tiger"
  install -Dm644 "completions/tiger.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/tiger.fish"
  install -Dm644 "completions/tiger.zsh" "${pkgdir}/usr/share/zsh/site-functions/_tiger"
}
