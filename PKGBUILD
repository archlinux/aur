# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cli-printing-press-bin
pkgver=4.36.3
pkgrel=1
pkgdesc="Every API has a secret identity"
arch=('x86_64' 'aarch64')
url="https://github.com/mvanhorn/cli-printing-press"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cli-printing-press_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cli-printing-press_linux_arm64.tar.gz")
sha256sums_x86_64=('0f26241ba437dce6cff5cf9628a74260b7ae3511fabafb3960b6e83b7250584d')
sha256sums_aarch64=('ce0275833b6361a38882bf8a9a4581ab160b474027f5d0f6b92bbe0ae3feb0ed')

package() {
  install -Dm755 "cli-printing-press" "${pkgdir}/usr/bin/cli-printing-press"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
