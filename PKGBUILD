# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=risingwave-bin
_pkgname=risingwave
pkgver=3.1.2
pkgrel=1
pkgdesc="Postgres-compatible streaming database for real-time event processing"
arch=('x86_64' 'aarch64')
url="https://github.com/risingwavelabs/risingwave"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/risingwavelabs/risingwave/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/risingwave-v${pkgver}-x86_64-unknown-linux.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/risingwave-v${pkgver}-aarch64-unknown-linux.tar.gz")
sha256sums=('43070e2d4e532684de521b885f385d0841030efa2b1a20bafb76133a5e1379c1')
sha256sums_x86_64=('a0a41b9d048b12ed9342af38986eb0aca9fbf3538140a225288dbf29946d5ad6')
sha256sums_aarch64=('7e9e64b30671bcfdd311b4192d78589fbb1b97b9280b127bf4859c121d30ca32')

package() {
  install -Dm755 risingwave -t "${pkgdir}/usr/bin"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
