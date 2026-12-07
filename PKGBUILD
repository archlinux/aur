# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pago-bin
pkgver=0.27.0
pkgrel=1
pkgdesc="Command-line password manager"
arch=('x86_64' 'aarch64')
url="https://github.com/dbohdan/pago"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/dbohdan/pago/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/pago-v${pkgver}-linux-amd64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/pago-v${pkgver}-linux-arm64.zip")
sha256sums=('19f1be1ef513d5c33ef7b9eeecafcaf9e7dcd4a445e3025ce07b02c54ccb529d')
sha256sums_x86_64=('851b37d1236d986b4e088f4e43cd482cd28d317c12179ebadf88f8361f2cff32')
sha256sums_aarch64=('6b741d7981c31df0b199f65de214ef34450a75af3192e909df23e750ab18f65e')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pago-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="pago-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/pago" "${pkgdir}/usr/bin/pago"
  install -Dm755 "${_dir}/pago-agent" "${pkgdir}/usr/bin/pago-agent"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
