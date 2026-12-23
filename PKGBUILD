# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gifgrep-bin
pkgver=0.4.8
pkgrel=1
pkgdesc="Search for GIFs from the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/steipete/gifgrep"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gifgrep_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gifgrep_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('855086ca8f3ffed9124679bd918b194849a9e99b3c3a9da8be12b7ee3d2087a2')
sha256sums_aarch64=('a315d307fffdc92746b86c750f083d8f98b21906c8ebf201b6bf588d4697725e')

package() {
  install -Dm755 "./gifgrep" "${pkgdir}/usr/bin/gifgrep"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
