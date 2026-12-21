# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=biomcp-bin
pkgver=1.0.0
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
sha256sums_x86_64=('a8fec36971fed3715ef7ad864d9cf1006422231121e74e79dc8b925678eaf976')
sha256sums_aarch64=('828906cb4eb5dae53b0116a4027837fa82fd69779bf7eabcfa42675c62b7de34')

package() {
  install -Dm755 "biomcp" "${pkgdir}/usr/bin/biomcp"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
