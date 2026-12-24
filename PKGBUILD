# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=biomcp-bin
pkgver=1.0.2
pkgrel=1
pkgdesc="Biomedical data access for AI agents over MCP"
arch=('x86_64' 'aarch64')
url="https://github.com/genomoncology/biomcp"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/genomoncology/biomcp/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/biomcp-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/biomcp-linux-arm64.tar.gz")
sha256sums=('43e30dabe7cb514a503d355d31ad1afc15f4326035fd227d200d84e3cc507404')
sha256sums_x86_64=('30730f88b18ae0142218e9a375ee5121d84cd642b7e58f2a3763e918540ce733')
sha256sums_aarch64=('0346a80b1873754ecce18ca6caca3c502374c2f7cdd43bb5702f6766ed64c8be')

package() {
  install -Dm755 "biomcp" "${pkgdir}/usr/bin/biomcp"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
