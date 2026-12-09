# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=azurehound-bin
pkgver=3.1.5
pkgrel=1
pkgdesc="Azure data exporter for BloodHound"
arch=('x86_64' 'aarch64')
url="https://github.com/SpecterOps/AzureHound"
license=('GPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/SpecterOps/AzureHound/v${pkgver}/LICENSE.md")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/AzureHound_v${pkgver}_linux_amd64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/AzureHound_v${pkgver}_linux_arm64.zip")
sha256sums=('01e2419d68912b7888cc2fd3889aba27b5291b693db4a42a1795428c925aba40')
sha256sums_x86_64=('d00646d15e5f76c2bbee74e43bb29fe8baa9132a6f3d70e1e7b9d2fe3a9519e5')
sha256sums_aarch64=('71ab44edb4f5cc378f0d05ac77ee11f3d3a565848fa134f0d3550a9fe02816e6')

package() {
  install -Dm755 "azurehound" "${pkgdir}/usr/bin/azurehound"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
