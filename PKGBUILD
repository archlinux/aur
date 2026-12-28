# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zerolang-bin
pkgver=0.18.2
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
sha256sums_x86_64=('adcc07325ce762a45d3f6f5f8b1c156a964884b7fab65f35f2f23bef5dfc4f84')
sha256sums_aarch64=('6abdebd769530d73e44a60bc43b7a3b20fb0a272e3a51cb3639efa083802ba8b')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/zero"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
