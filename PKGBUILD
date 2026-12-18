# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=octo-agent-bin
pkgver=1.18.6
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
sha256sums_x86_64=('b235c4cc36c9a4fb313e944b491c606205cfe77760c32099df3d2ab05d8c71c1')
sha256sums_aarch64=('c156486bdfde083e09c4e168faa84d77b906043a8ccdd02b8a8097ccf0c8d44c')

package() {
  install -Dm755 "octo" "${pkgdir}/usr/bin/octo"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
