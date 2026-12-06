# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sbsh-bin
pkgver=0.17.0
pkgrel=1
pkgdesc="Reproducible, persistent terminal sessions defined as code"
arch=('x86_64' 'aarch64')
url="https://github.com/eminwux/sbsh"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/eminwux/sbsh/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/sbsh-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/sbsh-linux-arm64")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('a00b7cba89c0d61f87a9092f8d87f67186d0fe5903bebe320a36eb6c0f04adc4')
sha256sums_aarch64=('eeb496579c3c7c156ecabf9b674b9f506cc1b67c72edd209285cd1ce0815e927')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/sbsh"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
