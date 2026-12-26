# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=parseable-bin
_pkgname=parseable
pkgver=3.2.10
pkgrel=1
pkgdesc="Observability platform for logs, metrics and traces on object storage"
arch=('x86_64' 'aarch64')
url="https://github.com/parseablehq/parseable"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/parseablehq/parseable/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/Parseable_OSS_x86_64-unknown-linux-gnu")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/Parseable_OSS_aarch64-unknown-linux-gnu")
sha256sums=('8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef')
sha256sums_x86_64=('bc65a29ed2f9e8f7091d303674ffead321981caaa4930d7d02112e462a931552')
sha256sums_aarch64=('b0462c1ae5b0c4a75a3157e28524b2b6d16676ed538985a59cb646761cda23b3')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
