# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lathe-bin
pkgver=0.8.0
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
sha256sums_x86_64=('7b2549e280775a0ef77283f88fcd8b1384bf811746f96d40e7de69569ea757de')
sha256sums_aarch64=('73e53e82cad59e0a8df5abe4b01dc6109cb5b71eb0d08467343c18715e537ffd')

package() {
  install -Dm755 "lathe" "${pkgdir}/usr/bin/lathe"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
