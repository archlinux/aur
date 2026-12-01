# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=statui-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="API health check TUI dashboard"
arch=('x86_64' 'aarch64')
url="https://github.com/mohamed-badry/statui"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/mohamed-badry/statui/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/statui-v${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/statui-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('d6b11628d92bc8529931d7ed4a7d33e7d05b5c87acc72f5a3048630ba729105b')
sha256sums_x86_64=('3c19ca1d99f158a31580b24683b2e8eb2d171d5b3d05d2d6c45fe3ce9f02706b')
sha256sums_aarch64=('65d0eb2ff2decec48c7d9962ff70f24d1e4badfb43c0ca7711d5711574d91801')

package() {
  install -Dm755 "statui" "${pkgdir}/usr/bin/statui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
