# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=manyacg-bin
pkgver=1.25.1
pkgrel=1
pkgdesc="Collect, organize and share anime artworks"
arch=('x86_64' 'aarch64')
url="https://github.com/krau/ManyACG"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/krau/ManyACG/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/manyacg-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/manyacg-v${pkgver}-linux-arm64.tar.gz")
sha256sums=('8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef')
sha256sums_x86_64=('1b043bf3e96a9ca26260d8e8e8548ca7cba0ad8f8989f46553a6c9ca8a9a4138')
sha256sums_aarch64=('b6891a48d4503e61066713fb0e5c64ac345f72587b13a938934eae82216ef6b5')

package() {
  install -Dm755 "manyacg" "${pkgdir}/usr/bin/manyacg"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
