# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=labctl-bin
pkgver=0.1.120
pkgrel=1
pkgdesc="Start remote iximiuz Labs microVM playgrounds from the command line"
arch=('x86_64' 'aarch64')
url="https://github.com/iximiuz/labctl"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/labctl_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/labctl_linux_arm64.tar.gz")
sha256sums_x86_64=('16219480c330ad96f1b8deb21c46515a1ec71b5fa5c9e0b0dd7f3cfe9765deb9')
sha256sums_aarch64=('cff5d8ca884a33e3d1a1606130c05242279530045e169636b6896fe52e243eab')

package() {
  install -Dm755 "labctl" "${pkgdir}/usr/bin/labctl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
