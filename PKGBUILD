# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=codeaf-bin
_pkgname=codeaf
pkgver=0.8.4
pkgrel=1
pkgdesc="Open-source software factory for open models"
arch=('x86_64' 'aarch64')
url="https://github.com/agent-field/codeaf"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/agent-field/codeaf/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/codeaf-linux-amd64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/codeaf-linux-arm64")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('0af6241aa8822be7ed97c9cf14b302393ff0dbac481a74c213cceba94f2a4315')
sha256sums_aarch64=('bf4c485c77d98a40c7163e9ccdd452d3c06065491d9b045f4e83fad4df13a39e')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/codeaf"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
