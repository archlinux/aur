# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mocks-bin
pkgver=1.0.9
pkgrel=1
pkgdesc="Mock REST API server generated from a JSON file"
arch=('x86_64' 'aarch64')
url="https://github.com/mocks-rs/mocks"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/mocks-rs/mocks/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mocks-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mocks-${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums=('07cb6498813699965e88032413c9aa00ded540f8067520d363ff2d391a59b0fc')
sha256sums_x86_64=('000afba397194cb71005e37f029c0172fab7f11ee491fa026a2fe26b264f94ee')
sha256sums_aarch64=('6c5e694673bf8fff73e740524c3957871d310147a81177cb86edef2eef86e4d2')

package() {
  install -Dm755 "./mocks" "${pkgdir}/usr/bin/mocks"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
