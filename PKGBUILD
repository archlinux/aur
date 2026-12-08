# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zaparoo-core-bin
pkgver=2.25.0
pkgrel=1
pkgdesc="Core service for Zaparoo"
arch=('x86_64' 'aarch64')
url="https://github.com/ZaparooProject/zaparoo-core"
license=('GPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zaparoo-linux_amd64-${pkgver}.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zaparoo-linux_arm64-${pkgver}.tar.gz")
sha256sums_x86_64=('1bc7c30c0bc266ed409904b0492027fd2f9fcdddf820c4440f58a198bb2df7cf')
sha256sums_aarch64=('abb9fbaab43192e8b8ae822e4e59f098db0f5df9990c37726f940dd36e70841b')

package() {
  install -Dm755 "zaparoo" "${pkgdir}/usr/bin/zaparoo"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
