# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ogcode-bin
pkgver=0.64.0
pkgrel=1
pkgdesc="Local-first AI teammate and agent environment"
arch=('x86_64' 'aarch64')
url="https://github.com/prasenjeet-symon/ogcode"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ogcode_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ogcode_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('c6751dce963de6bbd5faf008c820e2f03b9b029aa61e71d85c38f39423fbda2a')
sha256sums_aarch64=('b66fd85bd0fd114a9529206e26989d0473666573a041cac7b3f73dff11dcd587')

package() {
  install -Dm755 "ogcode" "${pkgdir}/usr/bin/ogcode"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
