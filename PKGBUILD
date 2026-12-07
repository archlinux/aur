# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=boring-registry-bin
pkgver=0.21.0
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
sha256sums_x86_64=('fedde5b70d1a61279c02a74ecca1af5e2ddc313cf5b043d5d97670299618b80d')
sha256sums_aarch64=('b4c08c4ce8c378efb1ffdbec257fac52d8d2bd20987a728b0f53dbb26945d242')

package() {
  install -Dm755 "boring-registry" "${pkgdir}/usr/bin/boring-registry"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
