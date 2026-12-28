# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=jimmy-bin
pkgver=1.1.32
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
sha256sums_x86_64=('8cb9c97d566e1612aae413e6f9e58740b3c50f7cc89a42be02f6f061d4579eb3')
sha256sums_aarch64=('79a6ba663fec3de5915eaf94cc00fb00d41be72313eda0cf32c5937ea08b307d')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/jimmy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
