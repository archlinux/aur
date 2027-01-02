# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=txtop-bin
_pkgname=txtop
pkgver=0.18.0
pkgrel=1
pkgdesc="Terminal display of the transaction mempool of a Cardano node"
arch=('x86_64' 'aarch64')
url="https://github.com/blinklabs-io/txtop"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/blinklabs-io/txtop/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/txtop-v${pkgver}-linux-amd64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/txtop-v${pkgver}-linux-arm64")
sha256sums=('73a1e2677d35c4a758ad552fa8bfc59079f583118d657342d7499e363fe23fd0')
sha256sums_x86_64=('b7505f558846980e5eb82e93926b4f0f32e912e7869da4b3fb5cea4534d56be8')
sha256sums_aarch64=('538539dab77ed7a391ccc7ddd73a4a32a37da775c7100e1ade15dd2b00f38d2d')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/txtop"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
