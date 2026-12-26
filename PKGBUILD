# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=entire-brain-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Memory layer for your Git repository"
arch=('x86_64' 'aarch64')
url="https://github.com/entireio/entire-brain"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/entireio/entire-brain/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/entire-brain_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/entire-brain_${pkgver}_linux_arm64.tar.gz")
sha256sums=('7e763e0342febb10b46d5ea3d513c7d07a59dc09be3c508d01de899b6086fe25')
sha256sums_x86_64=('bea0d1d70d4fac22ab209fc78943603197e7db7f39fe92a2858ef8c2f8d6c0de')
sha256sums_aarch64=('68a9d88bfe569c29afe1902c1a13bbab7ef1981c4d40139c0d017f85234ac269')

package() {
  install -Dm755 "entire-brain" "${pkgdir}/usr/bin/entire-brain"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
