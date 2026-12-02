# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=proxsave-bin
pkgver=0.47.2
pkgrel=1
pkgdesc="Configuration backup and disaster recovery for Proxmox VE and PBS hosts"
arch=('x86_64')
url="https://github.com/tis24dev/proxsave"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/proxsave_${pkgver}_linux_amd64.tar.gz")
sha256sums_x86_64=('0e9afe026751296f7ce064ca0cd303e01c63fbdedfad2565a12d0f41ac3afdea')

package() {
  install -Dm755 "proxsave" "${pkgdir}/usr/bin/proxsave"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
