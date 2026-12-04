# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bloom-bin
pkgver=0.2.4
pkgrel=1
pkgdesc="A highly efficient Bloom filter library and command line tool written in Go"
arch=('x86_64')
url="https://github.com/dcso/bloom"
license=('BSD-2-Clause')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/dcso/bloom/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/bloom_linux_amd64.bin")
sha256sums=('fd8e289eb24382a80f9d08f91a7d570eb2d3889bd9a9280c27e7d06372830666')
sha256sums_x86_64=('8992544016f32f584a25e50e671259042ea03ebf2bc3c5cf9bb82db43b39e33d')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/bloom"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
