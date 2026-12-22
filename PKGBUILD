# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=skill-up-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="Evaluate AI agent skills and environments"
arch=('x86_64' 'aarch64')
url="https://github.com/alibaba/skill-up"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/skill-up_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/skill-up_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('257077b88543145d179f24a84431680f24d730233edb3c0098c66be75b558d57')
sha256sums_aarch64=('ec5a2472c9aacd261282e032d2cabb3d8b40d182423b1e3396e773cfcbb36f40')

package() {
  install -Dm755 "skill-up" "${pkgdir}/usr/bin/skill-up"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
