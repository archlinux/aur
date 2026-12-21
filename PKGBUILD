# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=llmio-bin
pkgver=0.10.5
pkgrel=1
pkgdesc="LLM gateway with weighted load balancing, observability and cost tracking"
arch=('x86_64' 'aarch64')
url="https://github.com/atopos31/llmio"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/llmio_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/llmio_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('18651783da0ed774e1e54b5b36c2dcf53ad3417f742f46376a9be35898aa2cf1')
sha256sums_aarch64=('b90bac89ff1e9e6a4eb0f1bf7f5055852bd5834743d374436395481db87339c7')

package() {
  install -Dm755 "llmio" "${pkgdir}/usr/bin/llmio"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
