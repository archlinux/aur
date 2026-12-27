# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=issuerd-bin
pkgver=0.5.0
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
sha256sums_x86_64=('1ba1d543f0415978a9318e0653e2f8081b504bde336e1183534492808b8572a1')
sha256sums_aarch64=('7815feabd8d139c8545598c0f82717c7a59a75ba06a234d8259d22af935d5ef3')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="issuerd_${pkgver}_linux_amd64" ;;
    aarch64) _dir="issuerd_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/issuerd" "${pkgdir}/usr/bin/issuerd"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
