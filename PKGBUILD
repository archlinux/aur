# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=docktail-bin
pkgver=1.9.3
pkgrel=1
pkgdesc="Label-based Tailscale Services for Docker containers"
arch=('x86_64' 'aarch64')
url="https://github.com/marvinvr/docktail"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/docktail_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/docktail_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('72437a7a3e912988b945cda9d2b47eea1b539a4d6dd6480d0ccce8f3fa1181cd')
sha256sums_aarch64=('8dfc8e90a65d49e6454cbc874ebbc82fc2b1c779c955fee1508417587a20af19')

package() {
  install -Dm755 "docktail" "${pkgdir}/usr/bin/docktail"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
