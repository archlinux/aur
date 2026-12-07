# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gremlins-bin
pkgver=0.8.0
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
sha256sums_x86_64=('9308a3f2523a19ce6938ddd12912b61f8cc45c4ef39e9d9f7560032968518de0')
sha256sums_aarch64=('d4c8b27519b68d32a2d21f439affe4950756b529c3a63b57a0e6d48312d7a5a4')

package() {
  install -Dm755 "gremlins" "${pkgdir}/usr/bin/gremlins"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
