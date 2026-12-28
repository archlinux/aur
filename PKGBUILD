# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=biomcp-bin
pkgver=1.0.3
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
sha256sums_x86_64=('3875f7a6d7e9ec9d1674976c33f0bb5612b6c795060e239adbb2eb7e187dd9b3')
sha256sums_aarch64=('836e2d79a8a859ac84c8c490f5bd52aaa23f8ad0d40d0f44a706788080815d70')

package() {
  install -Dm755 "biomcp" "${pkgdir}/usr/bin/biomcp"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
