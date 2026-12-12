# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=clarinet-bin
pkgver=4.3.0
pkgrel=1
pkgdesc="Write, test and deploy smart contracts for the Stacks blockchain"
arch=('x86_64' 'aarch64')
url="https://github.com/stx-labs/clarinet"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/stx-labs/clarinet/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/clarinet-linux-x64-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/clarinet-linux-arm64-musl.tar.gz")
sha256sums=('b98fbb37db5b23bc5cfdcd16793206a5a7120a7b01f75374e5e0888376e4691c')
sha256sums_x86_64=('3471ff0275ebe2397909e31866bfdc94af8997a1f0449f9f16c9e8a0d3c62677')
sha256sums_aarch64=('bd97b55ecb0b0d72f03f72ffa0f65003ef496a167d23b86a70ce38501e1ee492')

package() {
  install -Dm755 "clarinet" "${pkgdir}/usr/bin/clarinet"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
