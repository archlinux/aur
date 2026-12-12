# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=octo-agent-bin
pkgver=1.18.4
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
sha256sums_x86_64=('24e5db28890b34c32678ad08a462b19d32054d17fc42880ba7a0146cfa3fde75')
sha256sums_aarch64=('31c7baa9f01ab82234fc83ac4bd8882615ef9d47795abafb9c94ad57355db9c9')

package() {
  install -Dm755 "octo" "${pkgdir}/usr/bin/octo"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
