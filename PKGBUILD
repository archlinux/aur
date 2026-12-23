# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=khi-bin
_pkgname=khi
pkgver=0.63.0
pkgrel=1
pkgdesc="Kubernetes History Inspector, a log viewer for Kubernetes troubleshooting"
arch=('x86_64')
url="https://github.com/googlecloudplatform/khi"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/googlecloudplatform/khi/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/khi-linux-amd64")
sha256sums=('58d1e17ffe5109a7ae296caafcadfdbe6a7d176f0bc4ab01e12a689b0499d8bd')
sha256sums_x86_64=('1e77830574eadcc585d522de3cd4d6c414c4991b37d4cf5c002a2469dfef118a')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/khi"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
