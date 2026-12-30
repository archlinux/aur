# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gopy-bin
pkgver=0.6.3
pkgrel=1
pkgdesc="gopy generates a CPython extension module from a go package"
arch=('x86_64' 'aarch64')
url="https://github.com/go-python/gopy"
license=('BSD-3-Clause')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gopy_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gopy_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('7912c01a119bd52349aec86de2c799c8d021f5d5785cd2471951105372e9d46c')
sha256sums_aarch64=('a8de7d364b4a66ef87be82d1ad05fd473f6d4cc1fbd7faf5d4c41401dadfa51d')

package() {
  install -Dm755 "gopy" "${pkgdir}/usr/bin/gopy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
