# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=goplaces-bin
pkgver=0.5.1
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
sha256sums_x86_64=('ad33f744eda3b4eb8e0711b3f2d512b49ac3d69e5fe4cc509fcd1e1b6398bbc3')
sha256sums_aarch64=('8785b7225291c6d040f127c1fe3e3823970fa71aa02260d61174d98d5126e484')

package() {
  install -Dm755 "./goplaces" "${pkgdir}/usr/bin/goplaces"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
