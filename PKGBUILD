# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=azurehound-bin
pkgver=3.1.6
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
sha256sums_x86_64=('42a374587947aaeee82753a57b8940bba342886bbb182bb930c5b33f8960a037')
sha256sums_aarch64=('9c0d9a630ff4700265d75a2912b2cacfb438305b3d2bf2efd707ced9551b167d')

package() {
  install -Dm755 "azurehound" "${pkgdir}/usr/bin/azurehound"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
