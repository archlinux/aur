# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=apprise-go-bin
pkgver=0.4.2
pkgrel=1
pkgdesc="Go port of the Apprise notification library and CLI"
arch=('x86_64' 'aarch64')
url="https://github.com/unraid/apprise-go"
license=('BSD-2-Clause')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/unraid/apprise-go/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/apprise-go-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/apprise-go-linux-arm64")
sha256sums=('04c2c31515d8e9388275e9a37e0c7a2c6323dc28fb6a0d02bfecde9a4aa9fb12')
sha256sums_x86_64=('12d77ad5601165af049de9d754febf28204f82878f8dece4f58b7d696526b9f4')
sha256sums_aarch64=('d29f4ffe6f5a7d995013306f2f67cfea7fe06fd995d8343d05c88861721246dc')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/apprise-go"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
