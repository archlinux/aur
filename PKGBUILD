# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tokenfold-bin
_pkgname=tokenfold
pkgver=0.6.2
pkgrel=1
pkgdesc="Private, provider-neutral context compression for LLMs"
arch=('x86_64' 'aarch64')
url="https://github.com/snchimata/tokenfold"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/snchimata/tokenfold/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/tokenfold-x86_64-unknown-linux-musl")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/tokenfold-aarch64-unknown-linux-musl")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('e2c037902c93ff983b0bca8d91baeaea44d42d7923fcb86882ecfd8fb3f3d800')
sha256sums_aarch64=('cbc31189b48446303526f48202207cec25d931a117633119dcafde136a8c102f')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/tokenfold"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
