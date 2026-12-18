# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=labctl-bin
pkgver=0.1.126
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
sha256sums_x86_64=('6dcb57d0436f9dd5028977dade197685ee17a3cb63e932db3c0da8e1b17c436d')
sha256sums_aarch64=('cb48b86560a32edcaa23ece78d6e4d79ed29e7edd3aec368b4fb73e133b5c8a8')

package() {
  install -Dm755 "labctl" "${pkgdir}/usr/bin/labctl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
