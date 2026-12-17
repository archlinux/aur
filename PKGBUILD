# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mdschema-bin
pkgver=0.17.1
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
sha256sums_x86_64=('df6942e05e9181b1c06155d81bb7206a09444e9505e23730bf437d3c833bb230')
sha256sums_aarch64=('b649cd8076884b457e6d55cdf856ed25aadaa6fc3050ad67670b125b3276947d')

package() {
  install -Dm755 "mdschema" "${pkgdir}/usr/bin/mdschema"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
