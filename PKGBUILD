# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zwasm-bin
pkgver=2.12.2
pkgrel=1
pkgdesc="Fast, spec-compliant WebAssembly runtime"
arch=('x86_64' 'aarch64')
url="https://github.com/zwasm/zwasm"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/zwasm/zwasm/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zwasm-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zwasm-linux-aarch64.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('0edbf2b8e1e5214b41bd3a757ec753386f17d33f3fbf596d10dc4ccd333aff17')
sha256sums_aarch64=('1553a7abb8a0096c05f41060c916b5e3f31d79573d33c19a521f4e2ce33af2fe')

package() {
  install -Dm755 "zwasm" "${pkgdir}/usr/bin/zwasm"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
