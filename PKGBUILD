# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=newt-bin
pkgver=1.22.1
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
sha256sums_x86_64=('d5f5890bd2ae8bd58dd6f22c6a4314b59a9edae050e872786ffddc50110b8bfb')
sha256sums_aarch64=('2a3479d2167d71648201d250c154071073c5b87eacac70f5515ed6d3dcb83f34')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/newt"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
