# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=go-camo-bin
pkgver=3.3
pkgrel=1
pkgdesc="Secure image proxy server"
arch=('x86_64' 'aarch64')
url="https://github.com/cactus/go-camo"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_gover=go1275
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/cactus/go-camo/v${pkgver}/LICENSE.md")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/go-camo-${pkgver}.${_gover}.linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/go-camo-${pkgver}.${_gover}.linux-arm64.tar.gz")
sha256sums=('4d6ddf005ea9b925c44a1725a89e6b8510e98179f1aee6f1081d1315bfe3cba7')
sha256sums_x86_64=('42f7230b2d3d7dd97c20ef4e604d7f251b7e2a045da36eef1815a25e71d9fb50')
sha256sums_aarch64=('6b6fcd1dea9962bb64fc6c296b998c787c47f8575cfec4d867a027811865a122')

package() {
  install -Dm755 "go-camo-${pkgver}/bin/go-camo" "${pkgdir}/usr/bin/go-camo"
  install -Dm755 "go-camo-${pkgver}/bin/url-tool" "${pkgdir}/usr/bin/url-tool"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "go-camo-${pkgver}/man/url-tool.1" -t "${pkgdir}/usr/share/man/man1"
  install -Dm644 "go-camo-${pkgver}/man/go-camo.1" -t "${pkgdir}/usr/share/man/man1"
}
