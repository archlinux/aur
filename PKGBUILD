# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gh-infra-bin
pkgver=0.22.1
pkgrel=1
pkgdesc="Declarative GitHub infrastructure management via YAML"
arch=('x86_64' 'aarch64')
url="https://github.com/babarot/gh-infra"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gh-infra_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gh-infra_linux_arm64.tar.gz")
sha256sums_x86_64=('f814a99c93c6af74ffa71d64381209f77a0e649d22e035cda50d4d91b3b14c6e')
sha256sums_aarch64=('04c36cec43f309266d02b03d7b154567f65ed90a87b92a6c529ca140158032bb')

package() {
  install -Dm755 "gh-infra" "${pkgdir}/usr/bin/gh-infra"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
