# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agav-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Terminal AI coding assistant for real repositories"
arch=('x86_64' 'aarch64')
url="https://github.com/prapaa-ai/agav"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/prapaa-ai/agav/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64-agav::${_dl}/agav-linux-x64")
source_aarch64=("${pkgname}-${pkgver}-aarch64-agav::${_dl}/agav-linux-arm64")
sha256sums=('04fc7cd47b2085b0fa51c6c4ada3586ea6b9dcb3ff4fe81f931f8a902af51961')
sha256sums_x86_64=('4fd849e127347db9f585015cc32e868ed1aab289722b0973a8167685bbc51fc2')
sha256sums_aarch64=('92e59fa43502b854a6cd6114c727401ed06e2b1c57de7f260ee49f2814d3d164')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}-agav" "${pkgdir}/usr/bin/agav"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
