# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=boring-registry-bin
pkgver=0.21.1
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
sha256sums_x86_64=('3f35ce6380157a0e630d3b0a376b1f0d546897b8f82c1eb55db0a5eefa7462cf')
sha256sums_aarch64=('890dfee384476251769d54dd1553e174195b1d31f1459761da9b8d1317bfc36b')

package() {
  install -Dm755 "boring-registry" "${pkgdir}/usr/bin/boring-registry"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
