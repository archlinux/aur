# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mdschema-bin
pkgver=0.17.2
pkgrel=1
pkgdesc="Validate Markdown files against a declarative schema"
arch=('x86_64' 'aarch64')
url="https://github.com/jackchuka/mdschema"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mdschema_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mdschema_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('cd0db6d4be572630c516194fa08c5c8d2f18cf61ec8385e85db5a6917006c866')
sha256sums_aarch64=('4db4f10221ec7897a75bbdd852193a1e8fc1e02a20cf3073c059477c7d3357ba')

package() {
  install -Dm755 "mdschema" "${pkgdir}/usr/bin/mdschema"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
