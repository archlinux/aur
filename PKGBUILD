# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lathe-bin
pkgver=0.9.1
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
sha256sums_x86_64=('9a7bf5cd099b19602b7263cb8f542261705fac53ba24b9189b48675b3fc19952')
sha256sums_aarch64=('78cf4defebbb3a8574d37f9615015e321e8b25239a4833362e4f50f40c55c260')

package() {
  install -Dm755 "lathe" "${pkgdir}/usr/bin/lathe"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
