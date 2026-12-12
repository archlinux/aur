# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gokvm-bin
pkgver=0.0.8
pkgrel=1
pkgdesc="Tiny KVM-based x86 hypervisor that boots Linux"
arch=('x86_64')
url="https://github.com/bobuhiro11/gokvm"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gokvm_${pkgver}_linux_amd64.tar.gz")
sha256sums_x86_64=('0a3791e8ad63235d6c4c8d4e7b872781a946df733cce5f68dad46d3f92207d7a')

package() {
  install -Dm755 "gokvm" "${pkgdir}/usr/bin/gokvm"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
