# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=boring-registry-bin
pkgver=0.21.2
pkgrel=1
pkgdesc="Simple Terraform provider and module registry"
arch=('x86_64' 'aarch64')
url="https://github.com/boring-registry/boring-registry"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/boring-registry_${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/boring-registry_${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('2451ef17429042c2d579238b85f6df65531bfeaaa2956be2d809bb70879cf7f4')
sha256sums_aarch64=('3939592e1ee774aa982df73f68698a14b983c7916f7ac71fcd41653a203d97f3')

package() {
  install -Dm755 "boring-registry" "${pkgdir}/usr/bin/boring-registry"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
