# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agenvoy-bin
pkgver=1.6.13
pkgrel=1
pkgdesc="Local AI agent harness that runs continuously with auto-built tools, MCP and Ollama"
arch=('x86_64' 'aarch64')
url="https://github.com/pardnchiu/Agenvoy"
license=('AGPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/pardnchiu/Agenvoy/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/agen-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/agen-v${pkgver}-linux-arm64.tar.gz")
sha256sums=('c0812640ad72afdf560e00c5039c13c9f7ebcc07f697fb67154db231163c569a')
sha256sums_x86_64=('7c8b368ae6a2648a206c7b2925940c31a69bc25f9b8354e3be5e27f07ac79310')
sha256sums_aarch64=('7df7ee43621c713c274928773ed35977fa056baac426b635bca9862d0ffb2d38')

package() {
  install -Dm755 "agen" "${pkgdir}/usr/bin/agen"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
