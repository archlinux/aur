# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kubebuddy-bin
pkgver=0.0.40
pkgrel=1
pkgdesc="Kubernetes cluster health, security and configuration scanner"
arch=('x86_64' 'aarch64')
url="https://github.com/KubeDeckio/KubeBuddy"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kubebuddy_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kubebuddy_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('83753f876e7ac325177048a2a1840d59c78c49b98ae392122ba6c1922555acf7')
sha256sums_aarch64=('47423197f3afe51f1c13d46805a60cedfe5e653d7b9f9004b0fd342195860f1b')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="kubebuddy_${pkgver}_linux_amd64" ;;
    aarch64) _dir="kubebuddy_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/kubebuddy" "${pkgdir}/usr/bin/kubebuddy"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
