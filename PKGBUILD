# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=octo-agent-bin
pkgver=1.18.7
pkgrel=1
pkgdesc="Self-hosted AI agent in a single binary"
arch=('x86_64' 'aarch64')
url="https://github.com/open-octo/octo-agent"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/octo_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/octo_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('f24d45bb8b00d9892e54f1a8faf521959fbd12d7ffc3ac4a572d506137a9a943')
sha256sums_aarch64=('73529b3d1f9222db7bc6b1ea24e08d8aef5ea22a01d252a055cab12c978fa7e9')

package() {
  install -Dm755 "octo" "${pkgdir}/usr/bin/octo"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
