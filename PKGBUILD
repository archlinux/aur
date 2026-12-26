# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=langspan-bin
pkgver=0.74.4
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
sha256sums_x86_64=('780b6edd91a8180fb330b62b1481b9d727e7f1aeb2ca0b574eb79ddc6c88103f')
sha256sums_aarch64=('a7fa1b67ac8ed68f62cb8fd489e5c6a28991822d1d371cb2a67fcd50bca4c551')

package() {
  cd "langspan-v${pkgver}-${CARCH}-unknown-linux-gnu"
  install -Dm755 "langspan" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "NOTICE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "THIRD-PARTY-LICENSES.html" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
