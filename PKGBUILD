# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=regolith-bin
pkgver=1.9.0
pkgrel=1
pkgdesc="Minecraft Bedrock add-on compiler pipeline"
arch=('x86_64' 'aarch64')
url="https://github.com/Bedrock-OSS/regolith"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/regolith_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/regolith_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('f76be8279f7d4c885f67ae510a18c778237a6d4a8bc5d825cdfdf7e34206db1d')
sha256sums_aarch64=('775aaeb11338818ad5d8d957b5840e23b9d63869e5b49589e31e6de8f6a66d9c')

package() {
  install -Dm755 "regolith" "${pkgdir}/usr/bin/regolith"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE.rtf" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
