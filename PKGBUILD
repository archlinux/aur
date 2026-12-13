# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=issuerd-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Fast Keycloak-compatible IAM server"
arch=('x86_64' 'aarch64')
url="https://github.com/issuerd/issuerd"
license=('Apache-2.0')
depends=('glibc' 'krb5' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/issuerd_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/issuerd_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('56da7c0b7f9ea9b741bcdcb905e511ffbc524b035a45f72ac7df8290e6393c92')
sha256sums_aarch64=('973f2b0192ea921bfa98d1602c6bce370372b1966e3ad71b5d9ffb1626ca8fe0')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="issuerd_${pkgver}_linux_amd64" ;;
    aarch64) _dir="issuerd_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/issuerd" "${pkgdir}/usr/bin/issuerd"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
