# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=issuerd-bin
pkgver=0.3.1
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
sha256sums_x86_64=('ef94e95382e0c73c262a4e681b0fb2f09a87a8d3f09163c95fab793a93579bcc')
sha256sums_aarch64=('bcc1ec7d2e36517c69a4bc9ddeeeb1d9f987077f94f9f9a566fe845a3ffd8f32')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="issuerd_${pkgver}_linux_amd64" ;;
    aarch64) _dir="issuerd_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/issuerd" "${pkgdir}/usr/bin/issuerd"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
