# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=portato-bin
pkgver=1.13.0
pkgrel=1
pkgdesc="SSH port-forwarding manager with a TUI"
arch=('x86_64' 'aarch64')
url="https://github.com/portuber/portato"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/portato_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/portato_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('197a24c2a2c3c7e372f5d888cdb3bc87dfc06fd4ef7f9b94d6b4366f32fac757')
sha256sums_aarch64=('261c4177aa7c4af6d8773dc31594fcb8b5ca1a40c0c77ec1fba729dadc4f95c4')

package() {
  install -Dm755 "portato" "${pkgdir}/usr/bin/portato"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
