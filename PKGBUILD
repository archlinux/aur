# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=daptin-bin
pkgver=0.13.75
pkgrel=1
pkgdesc="Self-hosted application server for schema-driven APIs, identity, files, automation, integrations, realtime, metering, and protocols"
arch=('x86_64' 'aarch64')
url="https://github.com/daptin/daptin"
license=('LGPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/daptin-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/daptin-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('397a612fffa310f85a084db9b27551779808eb795e38f0ef983c040046ba4076')
sha256sums_aarch64=('e80c1bbf7a8a62885e770df9b3aadf9c54e51156eaa7087da4daaaa5372e9bde')

package() {
  install -Dm755 "./daptin" "${pkgdir}/usr/bin/daptin"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
