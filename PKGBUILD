# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=fogg-bin
pkgver=0.92.57
pkgrel=1
pkgdesc="Manage infrastructure as code with less pain"
arch=('x86_64' 'aarch64')
url="https://github.com/chanzuckerberg/fogg"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/chanzuckerberg/fogg/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/fogg_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/fogg_${pkgver}_linux_arm64.tar.gz")
sha256sums=('ff51f32157d9a53b482bddb1552ea7bb7d8152a8e9e6e72d1a535b37e3276c09')
sha256sums_x86_64=('d8403d9fde7526dfd0f58a4ae8b01e654b9355111761b7fc67d8c0267244d146')
sha256sums_aarch64=('1102b0624e806474a2a929d978cd33ce1c2d86cea90f0761e27cdb3aa7659d19')

package() {
  install -Dm755 "fogg" "${pkgdir}/usr/bin/fogg"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
