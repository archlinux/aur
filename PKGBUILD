# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=promxy-bin
_pkgname=promxy
pkgver=0.0.97
pkgrel=1
pkgdesc="Aggregating proxy for highly available Prometheus setups"
arch=('x86_64' 'aarch64')
url="https://github.com/jacksontj/promxy"
license=('MIT')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/jacksontj/promxy/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/promxy-v${pkgver}-linux-amd64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/promxy-v${pkgver}-linux-arm64")
sha256sums=('714407c304769bcc5222227c00d8b698fa060854e740f84ccba897cce6b54e03')
sha256sums_x86_64=('dd861108acf0f702c1d6e4e0a9777d5d20f855b7146b985e5d76419a1e6b5f91')
sha256sums_aarch64=('242b53c262612df8eaa7c8b26a2cb342e70386f5fd4d400b4312cf835744cef4')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/promxy"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
