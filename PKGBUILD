# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=threatcl-bin
pkgver=0.6.16
pkgrel=1
pkgdesc="Document threat models with HCL"
arch=('x86_64' 'aarch64')
url="https://github.com/threatcl/threatcl"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/threatcl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/threatcl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('cc89b09baaa5e7c3ec1d4ba56b22d9b9a8e69f052b2890d0785ba0d8dcb6675a')
sha256sums_aarch64=('71037593c705229a12220ff5c0634d354b76a8040f1f13a8ca2e586fed5cc604')

package() {
  install -Dm755 "threatcl" "${pkgdir}/usr/bin/threatcl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
