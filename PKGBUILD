# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gopy-bin
pkgver=0.6.2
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
sha256sums_x86_64=('4be64edbb79815b081a4ee9676aa15f695387a8b3d2537931b1ee05da3a5a2d9')
sha256sums_aarch64=('83e063a729bab4a0e711da36c4aa5b60da98c500a266d180433b4bc523a587ac')

package() {
  install -Dm755 "gopy" "${pkgdir}/usr/bin/gopy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
