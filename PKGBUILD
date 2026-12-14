# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=compozy-bin
pkgver=0.8.8
pkgrel=1
pkgdesc="An operating system for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/compozy/compozy"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/compozy_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/compozy_linux_arm64.tar.gz")
sha256sums_x86_64=('27ea8a97934ea744cdef6c01ef6769fd6c180aa9dbe6d82e4530846e8f8d94b6')
sha256sums_aarch64=('d82df307c628bc718bed504817cddabafc950a60f29d22a35bc140062d3631ad')

package() {
  install -Dm755 "compozy" "${pkgdir}/usr/bin/compozy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
