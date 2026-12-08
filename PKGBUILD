# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=goodls-bin
pkgver=3.5.0
pkgrel=1
pkgdesc="Download shared files and folders from Google Drive"
arch=('x86_64' 'aarch64')
url="https://github.com/tanaikech/goodls"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/tanaikech/goodls/v${pkgver}/LICENCE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/goodls_linux_amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/goodls_linux_arm64")
sha256sums=('5d1734d93d4257cd1b4fcce1df05106048da5ef0929cebdeea8f7c65b98fe222')
sha256sums_x86_64=('3c2d6f33750507e30ba77e25910f723ce8c1f9c3546b0b0ae08e353d59db015e')
sha256sums_aarch64=('05a132e455b77fd0b336ce3117edafd1e0df2723abcd4808492beabf8b445f70')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/goodls"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
