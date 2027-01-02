# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=flate-bin
pkgver=0.8.4
pkgrel=1
pkgdesc="Inflate, validate and diff Flux resources"
arch=('x86_64' 'aarch64')
url="https://github.com/home-operations/flate"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/flate_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/flate_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('e65513162289ffb8e8cd33fd5fc1ceb54d3699987cbb5a65aec4b5a83b9cd6e6')
sha256sums_aarch64=('7b378116edaf9fc8fe85554f617a4e5840952bec0db70d06aa8ee1468197509e')

package() {
  install -Dm755 "flate" "${pkgdir}/usr/bin/flate"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
