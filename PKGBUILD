# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=jimmy-bin
pkgver=1.1.34
pkgrel=1
pkgdesc="Convert notes from many note apps to Markdown"
arch=('x86_64' 'aarch64')
url="https://github.com/marph91/jimmy"
license=('GPL-3.0-only')
depends=('zlib' 'glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/marph91/jimmy/v${pkgver}/license")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/jimmy-linux")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/jimmy-linux-aarch64")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('229313fa98e2a73c65d6090e454ea1c62ee4c33b59a88808b02abf3ebfc4aea2')
sha256sums_aarch64=('aba961b581f3fe96e2ce6ef36c33ffdd6a596e9634d4c82133034a7e6e7c8b2b')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/jimmy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
