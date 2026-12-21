# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mtui-bin
pkgver=1.13.6
pkgrel=1
pkgdesc="A terminal client for Modbus industrial devices"
arch=('x86_64' 'aarch64')
url="https://github.com/inowattio/mtui"
license=('GPL-2.0-only')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/inowattio/mtui/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/mtui-v${pkgver}-x86_64-unknown-linux-gnu")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/mtui-v${pkgver}-aarch64-unknown-linux-gnu")
sha256sums=('8177f97513213526df2cf6184d8ff986c675afb514d4e68a404010521b880643')
sha256sums_x86_64=('75ae50fdd55bb98f04cd8ab21f8d95117acfca63caa6afdba92083d4a78d05dc')
sha256sums_aarch64=('c674a01eb151a989407971cc1072663e995748cceae849b79f6bfdc6dbe61471')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/mtui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
