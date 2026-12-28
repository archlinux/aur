# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=webp_server_go-bin
pkgver=0.16.5
pkgrel=1
pkgdesc="Go version of WebP Server"
arch=('x86_64' 'aarch64')
url="https://github.com/webp-sh/webp_server_go"
license=('GPL-3.0-only')
depends=('glib2' 'glibc' 'libvips')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/webp-sh/webp_server_go/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/webp-server-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/webp-server-linux-arm64")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('59b3cd2d12f1ff574b3ebf43d03e9492028423431b92212c5083ce08583c7f8a')
sha256sums_aarch64=('a11a2c1501e5a9e928ce204bb4c5d8b615f242a9b29be99584969a155ed7abdf')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/webp-server"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
