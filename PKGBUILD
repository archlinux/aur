# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=term-llm-bin
pkgver=0.9.155
pkgrel=1
pkgdesc="Multipurpose LLM tool for the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/term-llm/term-llm"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/term-llm_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/term-llm_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('50bd1e19bf331dc1d47a854197bafbc3284fbbf98359e1691503435eb87224a0')
sha256sums_aarch64=('2994e213f7779b2bfe47e856e4343ba3392e6a3fa947f30a3f934b808d3a4f7a')

package() {
  install -Dm755 "term-llm" "${pkgdir}/usr/bin/term-llm"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "internal/codemode/LICENSE.quickjs-ng" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "internal/codemode/LICENSE.quickjs-wasi" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "internal/reflow/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "internal/terminal/renderer/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "internal/terminal/runtime/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
