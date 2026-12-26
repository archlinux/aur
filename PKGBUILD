# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=deceptifeed-bin
pkgver=0.70.0
pkgrel=1
pkgdesc="Honeypot servers with an integrated threat feed"
arch=('x86_64' 'aarch64')
url="https://github.com/r-smith/deceptifeed"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/r-smith/deceptifeed/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/deceptifeed_${pkgver}_linux_x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/deceptifeed_${pkgver}_linux_ARM64.tar.gz")
sha256sums=('56b0a39da2f45f9db6713737ed461a3b36225240ee51bac2bd9cb1d0fc510364')
sha256sums_x86_64=('d07647090a1934839036d288b0fea57e77f6cf1c9f524396fec985f604e3a0b6')
sha256sums_aarch64=('d88a193d25fcedb412696d00dd780d27e5c80914c8e96c7929165ef94636cd2a')

package() {
  install -Dm755 "deceptifeed/deceptifeed" "${pkgdir}/usr/bin/deceptifeed"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
