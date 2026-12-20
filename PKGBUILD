# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=langspan-bin
pkgver=0.67.0
pkgrel=1
pkgdesc="Coordinate Claude Code and Codex agents working in one Git checkout"
arch=('x86_64' 'aarch64')
url="https://github.com/Langspan/LangSpan.dev"
license=('Apache-2.0')
depends=('git' 'glibc' 'libgcc')
optdepends=('tmux: run swarms of agents')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/langspan-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/langspan-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('2a598ad380ff665ddf0c7da55217ac6068142f1ca68ef0c96a896df2ea7cbf00')
sha256sums_aarch64=('3fdd1b43085b9f495f6e19c883abbcb409dd244d982890ac4596a0aa0f10c42c')

package() {
  cd "langspan-v${pkgver}-${CARCH}-unknown-linux-gnu"
  install -Dm755 "langspan" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "NOTICE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "THIRD-PARTY-LICENSES.html" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
