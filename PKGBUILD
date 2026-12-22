# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gremlins-bin
pkgver=0.10.1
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
sha256sums_x86_64=('17072e014690bc9afd4bb249d1a3eca7ed1d8ea80fa85a81fc5e2b3b00f39b7c')
sha256sums_aarch64=('a2d4b59f3f6f1c4be3a8770c2b91f818408e57de33fdf75b5e6965332c7e0a0f')

package() {
  install -Dm755 "gremlins" "${pkgdir}/usr/bin/gremlins"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
