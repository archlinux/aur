# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=streamtop-bin
pkgver=1.10.0
pkgrel=1
pkgdesc="A terminal monitor for live video streams with real-time health checks"
arch=('x86_64' 'aarch64')
url="https://github.com/Jorji49/streamtop"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Jorji49/streamtop/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/streamtop-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/streamtop-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('17ae2f4382f88ddcc4dafa488d59401dbb0d3a59d7f1a967c715cd13fbfa9f3d')
sha256sums_x86_64=('e9c4b212366fda74880f7210504ba7e461774eeb95559c2361d712f1f0e4e8a1')
sha256sums_aarch64=('52e9a8541cd89fd01becb052bcea72c42abf5ecdf5c98ef46cfa1695a33c663f')

package() {
  install -Dm755 "streamtop" "${pkgdir}/usr/bin/streamtop"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
