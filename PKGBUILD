# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zerolang-bin
pkgver=0.13.0
pkgrel=1
pkgdesc="The Programming Language for Agents"
arch=('x86_64' 'aarch64')
url="https://github.com/vercel-labs/zerolang"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/vercel-labs/zerolang/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/zero-linux-x64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/zero-linux-arm64")
sha256sums=('6bbf26264f5a7a1cc2c15a85a1c99ce50322c5a270cfaaaba548987f07f1ae04')
sha256sums_x86_64=('5dce82f0f891e543450961059d6ead8211e61d5c52d0734b8046359ef9cc5f98')
sha256sums_aarch64=('1c5c80e982c6840a173ad859c2539920e593885b7ac109ec95f97de631453ac6')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/zero"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
