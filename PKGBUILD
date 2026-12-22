# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=proxsave-bin
pkgver=0.47.4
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
sha256sums_x86_64=('38d9b43507b774210cf42a18fbeb0cb2a8ea57f8e14cb7d0aad5711789da8d10')

package() {
  install -Dm755 "proxsave" "${pkgdir}/usr/bin/proxsave"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
