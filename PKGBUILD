# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lathe-bin
pkgver=0.9.0
pkgrel=1
pkgdesc="Generate command-line tools from OpenAPI, Swagger and google.api.http protos"
arch=('x86_64' 'aarch64')
url="https://github.com/lathe-cli/lathe"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/lathe_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/lathe_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('8b7d507b774686da246bb25d399cca661fc8c1abe573fdf5d4f2083afcf2c754')
sha256sums_aarch64=('432978986621349babc6e250ebd754dda73f959e971cc0345aa464ce0a2af1dc')

package() {
  install -Dm755 "lathe" "${pkgdir}/usr/bin/lathe"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
