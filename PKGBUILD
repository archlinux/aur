# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=newt-bin
pkgver=1.22.2
pkgrel=1
pkgdesc="Tunneled network connector for Pangolin"
arch=('x86_64' 'aarch64')
url="https://github.com/fosrl/newt"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/fosrl/newt/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/newt_linux_amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/newt_linux_arm64")
sha256sums=('8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef')
sha256sums_x86_64=('334b44de3c1de86e00317e913c5341c800bb68ff58de91b4cd0f3e732be83b18')
sha256sums_aarch64=('0213e092b9f9f1df5efd3390a94df3911b5fe987d019ac77a88e0e2aaed9b35c')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/newt"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
