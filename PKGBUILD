# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=aspect-cli-bin
pkgver=2026.52.3
pkgrel=1
pkgdesc="Correct, fast and usable Bazel wrapper CLI"
arch=('x86_64' 'aarch64')
url="https://github.com/aspect-build/aspect-cli"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/aspect-${pkgver}.x86_64_linux.bottle.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/aspect-${pkgver}.arm64_linux.bottle.tar.gz")
sha256sums_x86_64=('8c2819a3394d9b82760fe8ca77b24df1dbf01fda16c74939fcbedbd00350f626')
sha256sums_aarch64=('b70cfaea7b1fdc378541ea3192a601e6623a59125ea53f56999c54f8a60b2cdd')

package() {
  install -Dm755 "aspect/${pkgver}/bin/aspect" "${pkgdir}/usr/bin/aspect"
  install -Dm644 "aspect/${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "aspect/${pkgver}/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
