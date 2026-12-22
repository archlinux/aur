# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=goplaces-bin
pkgver=0.5.3
pkgrel=1
pkgdesc="Google Places command-line client"
arch=('x86_64' 'aarch64')
url="https://github.com/openclaw/goplaces"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/openclaw/goplaces/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/goplaces_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/goplaces_${pkgver}_linux_arm64.tar.gz")
sha256sums=('14293556b79940745123d0160c71d27ed0e9fe9b8a848093f3ed78f4853caafe')
sha256sums_x86_64=('e35fa2651e99b6bd8e6ad05e6a2acda1e36b96b785dbc16e81ed5e57a039bb32')
sha256sums_aarch64=('7d7b28772af8f5f54ac676de622065d36c22fea5dd387fb992b9a73b4c3d6775')

package() {
  install -Dm755 "./goplaces" "${pkgdir}/usr/bin/goplaces"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
