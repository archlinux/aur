# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pear-bin
pkgver=3.8.0
pkgrel=1
pkgdesc="Peer-to-peer install and deploy CLI"
arch=('x86_64' 'aarch64')
url="https://github.com/holepunchto/pear"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/holepunchto/pear/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/pear-linux-x64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/pear-linux-arm64.zip")
sha256sums=('cf90d659de5c1e6418267ab8043b756e65508ee5d8d50b29eb2d2fe444c2c3eb')
sha256sums_x86_64=('1c496c52c1802dbcd9436b3d789f508aa36fc55740de0c4cd7f6d9a8f8ba063b')
sha256sums_aarch64=('f460858cdc04cf3cea97e8d4cd77c9f5fddda3ed6a07ce92a890bc4a281dce6a')

package() {
  install -Dm755 "pear" "${pkgdir}/usr/bin/pear"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
