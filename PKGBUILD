# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lathe-bin
pkgver=0.7.0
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
sha256sums_x86_64=('6a91a86dc201fe53b3544978ce6b069e0e0f3bcf88ad31f237226eba7ab34a28')
sha256sums_aarch64=('c5710826fa3a80f2955516212a633482d1e45158938873f1dad7887982c252a3')

package() {
  install -Dm755 "lathe" "${pkgdir}/usr/bin/lathe"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
