# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=preq-bin
pkgver=0.1.34
pkgrel=1
pkgdesc="Detector for Common Reliability Enumerations (CREs) in logs and events"
arch=('x86_64' 'aarch64')
url="https://github.com/prequel-dev/preq"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/preq-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/preq-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('a399aad794b9b6c03426dab2b225e7c82cd542b9cf97ca4e36dae39e9d6d5ebd')
sha256sums_aarch64=('255ecc169438e07e97cf094bcf82d8bc32ec414bd4a3d59bc3d03be1d81a596d')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="preq-${pkgver}-linux_amd64" ;;
    aarch64) _dir="preq-${pkgver}-linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/preq" "${pkgdir}/usr/bin/preq"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
