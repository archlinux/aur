# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=azurehound-bin
pkgver=3.1.4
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
sha256sums_x86_64=('50ad1ca37a4198b61d4e00852c52785da52f4f909d2bde91db9da089fde49b37')
sha256sums_aarch64=('451598de339d7aa3402de69ab48446e154e1bb440175a2ad2e401b5b379ddefb')

package() {
  install -Dm755 "azurehound" "${pkgdir}/usr/bin/azurehound"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
