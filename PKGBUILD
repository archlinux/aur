# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mdschema-bin
pkgver=0.17.0
pkgrel=1
pkgdesc="Validate Markdown files against a declarative schema"
arch=('x86_64' 'aarch64')
url="https://github.com/jackchuka/mdschema"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mdschema_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mdschema_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('f9eb4361b7357fab7ebf8e53be0456f9f84882300cdf20477afce38d2e70a9f0')
sha256sums_aarch64=('cccb05bb0cec1febd18a5d88ca8c6d6c04c7c97dd1c8cf7298899aa9e27a0cc2')

package() {
  install -Dm755 "mdschema" "${pkgdir}/usr/bin/mdschema"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
