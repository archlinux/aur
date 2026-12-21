# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gremlins-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="Mutation testing for Go"
arch=('x86_64' 'aarch64')
url="https://github.com/go-gremlins/gremlins"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gremlins_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gremlins_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('9bdf6dc19f5686499ff3a7345f0e06694674bd9ac7c892ddfecc9209cb465f33')
sha256sums_aarch64=('ae38f4a744b60602f19bf6ad2ec812c405ec8133b1e10cd24f05022b6f28fcc8')

package() {
  install -Dm755 "gremlins" "${pkgdir}/usr/bin/gremlins"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
