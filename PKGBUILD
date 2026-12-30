# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=getspecstory-bin
pkgver=2.17.1
pkgrel=1
pkgdesc="Save and search AI coding agent conversations locally"
arch=('x86_64' 'aarch64')
url="https://github.com/specstoryai/getspecstory"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/specstoryai/getspecstory/v${pkgver}/LICENSE.txt")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/SpecStoryCLI_Linux_x86_64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/SpecStoryCLI_Linux_arm64.zip")
sha256sums=('43070e2d4e532684de521b885f385d0841030efa2b1a20bafb76133a5e1379c1')
sha256sums_x86_64=('562b196ce5db12253d2705e02cc0308ea51e6c9d949ec658b01c84bdebdd4016')
sha256sums_aarch64=('98059a3377c1190b2f6e0f10fd66f8934b219155125f9262ee7eaf6ae38b8687')

package() {
  install -Dm755 "specstory" "${pkgdir}/usr/bin/specstory"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
