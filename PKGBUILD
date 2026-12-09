# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=labctl-bin
pkgver=0.1.121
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
sha256sums_x86_64=('8a94a92a45fdec4f9ce8df3658fd744c6a8cbb620c29271fdcde4f7f85a7a20b')
sha256sums_aarch64=('c06b0c667e3b5957715b1e2b6051cc72e858fd30b6e1410ca9f05b3f78979132')

package() {
  install -Dm755 "labctl" "${pkgdir}/usr/bin/labctl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
