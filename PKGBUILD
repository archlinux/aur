# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sonoscli-bin
pkgver=0.4.3
pkgrel=1
pkgdesc="Control Sonos speakers from your terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/steipete/sonoscli"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/steipete/sonoscli/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/sonoscli_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/sonoscli_${pkgver}_linux_arm64.tar.gz")
sha256sums=('14293556b79940745123d0160c71d27ed0e9fe9b8a848093f3ed78f4853caafe')
sha256sums_x86_64=('1b1ce5c2b91d418b27d570b29b1983a26ccadef36cdf0d0181a0694bc3bd149c')
sha256sums_aarch64=('926bf4681ac6b309be50da565d6bebb78658a6fde4127945692ad3bddd9b190d')

package() {
  install -Dm755 "./sonos" "${pkgdir}/usr/bin/sonos"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
