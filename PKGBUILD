# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=vip-manager-bin
pkgver=5.1.0
pkgrel=1
pkgdesc="Manage a virtual IP based on state in etcd or Consul"
arch=('x86_64' 'aarch64')
url="https://github.com/cybertec-postgresql/vip-manager"
license=('BSD-2-Clause')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/vip-manager_${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/vip-manager_${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('fbdd4f846cf5e6f58d36802cad1527e7bc1e76b49a48bad585f35e19d209dd0e')
sha256sums_aarch64=('1a68ed7f548af550f5ef440aa407cf9da70ebf770fb85159dbe4c4d66167331b')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="vip-manager_${pkgver}_Linux_x86_64" ;;
    aarch64) _dir="vip-manager_${pkgver}_Linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/vip-manager" "${pkgdir}/usr/bin/vip-manager"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
