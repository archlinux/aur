# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kubehound-bin
_pkgname=kubehound
pkgver=1.6.7
pkgrel=1
pkgdesc="Build attack paths for Kubernetes clusters"
arch=('x86_64' 'aarch64')
url="https://github.com/datadog/kubehound"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/datadog/kubehound/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/kubehound-Linux-x86_64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/kubehound-Linux-aarch64")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('e64fbd9ca6374b6f68685b0fd4309649bdfa69faf77a17a0dad4596976599255')
sha256sums_aarch64=('197dc3e8c1709a3c1472fe40e921faaf7f88d1851ee8857cde70934cad063eab')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/kubehound"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
