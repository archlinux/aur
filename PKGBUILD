# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sower-bin
pkgver=1.9.1
pkgrel=1
pkgdesc="Cross-platform transparent proxy"
arch=('x86_64' 'aarch64')
url="https://github.com/sower-proxy/sower"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/sower-proxy/sower/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/sower-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/sower-linux-arm64.tar.gz")
sha256sums=('815ce12a7b01d1634356e74d364e57c24434dc270f2f837332dafd9c3e9ed3d5')
sha256sums_x86_64=('54937ae6bd2bccbf5c70fde9e39a901b17482ccbd2a245c66984859a01feae0d')
sha256sums_aarch64=('8a84fdd2a76c19f188de4c82ee450d6d61752f55e2d7a841f445dfcd37eca87b')

package() {
  install -Dm755 "sower" "${pkgdir}/usr/bin/sower"
  install -Dm755 "sowerd" "${pkgdir}/usr/bin/sowerd"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
