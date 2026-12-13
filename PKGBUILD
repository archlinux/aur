# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lific-bin
pkgver=3.0.4
pkgrel=1
pkgdesc="Local-first, lightweight issue tracker"
arch=('x86_64' 'aarch64')
url="https://github.com/VoidNullable/lific"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/VoidNullable/lific/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/lific-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/lific-linux-aarch64")
sha256sums=('eea6648f7d5c389db3a7ed39a7d450a7b0a34749aeae9afab8e3471dcf8fde96')
sha256sums_x86_64=('d0cb70067d3a4ae0ea8737d8f5dda49c6e3f7fab2b82c9c17bd0b7f3be4b20ff')
sha256sums_aarch64=('740ca460c8c4da5d18bec6fad745a09407faa765e244a306ef42a5e7e161d8fe')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/lific"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
