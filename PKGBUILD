# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sower-bin
pkgver=1.9.0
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
sha256sums_x86_64=('6a114c045c22197cb669a4309848d5aa73d7850f3c427571d4790b4af95c409c')
sha256sums_aarch64=('66d9b98aab4828fe793db66ab50d1eafd3de1444859e19afde5aa827118c17f0')

package() {
  install -Dm755 "sower" "${pkgdir}/usr/bin/sower"
  install -Dm755 "sowerd" "${pkgdir}/usr/bin/sowerd"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
