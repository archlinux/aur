# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=fauxrpc-bin
pkgver=0.31.0
pkgrel=1
pkgdesc="Fake gRPC, Connect and REST server from Protobuf and OpenAPI specs"
arch=('x86_64' 'aarch64')
url="https://github.com/sudorandom/fauxrpc"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/fauxrpc_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/fauxrpc_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('2d1743d7c5199739af4807eca2a22c8b689326f57097a850da37913692d1e4d5')
sha256sums_aarch64=('89642892530a0297379c080d5b1aca2773a08a798a6fec2513c987ee5fbc9c15')

package() {
  install -Dm755 "fauxrpc" "${pkgdir}/usr/bin/fauxrpc"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
