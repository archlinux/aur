# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pago-bin
pkgver=0.26.0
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
sha256sums_x86_64=('c4bfd151731da2a24ed69d1b4b78ec5d95a7ee61205c4522c4b03b66403c9510')
sha256sums_aarch64=('1d4723fa42bbc1c629ba102bfcb65b1abeedb4d5b566856ae505d44519f95115')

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
