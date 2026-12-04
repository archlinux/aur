# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=newt-bin
pkgver=1.21.0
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
sha256sums_x86_64=('a97491ec6ad1040feb63536725a40511c8902cfbfa4eb09163d056e3cf248e31')
sha256sums_aarch64=('70288c913c100be8ed9dba02514084a5d4b580ea39a55b8683352fb1bf78f6c0')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/newt"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
