# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=groma-bin
pkgver=1.0.0
pkgrel=2
pkgdesc="Keep your architecture as Markdown in Git"
arch=('x86_64' 'aarch64')
url="https://github.com/mrlesk/groma.md"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/mrlesk/groma.md/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/groma-bun-linux-x64-baseline")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/groma-bun-linux-arm64")
sha256sums=('b97c251e502d39094c7110c14f1c912d5b0cd30c4b03cd30b4f7a9f776960c48')
sha256sums_x86_64=('1c50b3d952e9f6d66086096f9b75c6b9fe33ffc8019ff42f054b7a1a7438877b')
sha256sums_aarch64=('b605966b5d1eef10c37ba253665249205e12504e7096ef495fdc5a161ed3efea')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/groma"
  ln -s groma "${pkgdir}/usr/bin/groma-bun"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
