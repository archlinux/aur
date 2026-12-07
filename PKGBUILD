# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=streamtop-bin
pkgver=1.9.0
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
sha256sums_x86_64=('43ed1d06c45f9f055b667db036eada36e34aefedab5d516795121291d4696f7c')
sha256sums_aarch64=('449ae704bbf76d5dbcef4f18e7cb620d825fb8ef2267ba6750e4c87214850a4b')

package() {
  install -Dm755 "streamtop" "${pkgdir}/usr/bin/streamtop"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
