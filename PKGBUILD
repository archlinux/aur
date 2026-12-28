# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cclens-bin
pkgver=0.6.1
pkgrel=1
pkgdesc="Inspect your Claude Code usage"
arch=('x86_64' 'aarch64')
url="https://github.com/lambdalisue/cclens"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/lambdalisue/cclens/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cclens-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cclens-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('b33f1865cc7966843924cc0dfec6acf95f52da6a1a4d355d6a6b26f43b924511')
sha256sums_x86_64=('fd17e64e36dc81d47dd459de36dc96143b23f849a68881d7ab4ae4073bf4e1a0')
sha256sums_aarch64=('39be0a35bcef4744ef213a771f1740ef224e49491d0f49a56afc34dc6a1c8ea1')

package() {
  install -Dm755 "cclens" "${pkgdir}/usr/bin/cclens"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
