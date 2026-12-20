# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=issuerd-bin
pkgver=0.4.1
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
sha256sums_x86_64=('0a90f5bc70152b8d92a133e9736fed3aaeff0e89470811c68a3f24f09d517331')
sha256sums_aarch64=('4daa33657a9968d1ed5044ae1fda69fb972b4a101fa77652f6d67dab3781145b')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="issuerd_${pkgver}_linux_amd64" ;;
    aarch64) _dir="issuerd_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/issuerd" "${pkgdir}/usr/bin/issuerd"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
