# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gremlins-bin
pkgver=0.9.2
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
sha256sums_x86_64=('51a3e4e62d8b4ab62026464202a96a9c2e1ccc08737b3e79e2e9c78313e09686')
sha256sums_aarch64=('766317ba80ec094db7f1a2d0ea2ff6a5b7f9587012b9cc10017f8d2b0f1443d9')

package() {
  install -Dm755 "gremlins" "${pkgdir}/usr/bin/gremlins"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
