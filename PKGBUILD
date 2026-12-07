# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=labctl-bin
pkgver=0.1.119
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
sha256sums_x86_64=('47a84e7ef3337b89831c2e9c86a1db43408fa3c9f0437f705da9e92c1259d179')
sha256sums_aarch64=('9489d1ced3fc33374ab179b1f2ba90b2381ccc62716f4e43a06329a48aef3faf')

package() {
  install -Dm755 "labctl" "${pkgdir}/usr/bin/labctl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
