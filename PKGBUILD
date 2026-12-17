# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rota-bin
pkgver=3.0.1
pkgrel=1
pkgdesc="Proxy rotation engine with IP management and health monitoring"
arch=('x86_64' 'aarch64')
url="https://github.com/alpkeskin/rota"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rota_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/rota_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('f844af2041df079ccb3b38503e498feeb6f90a41777fd90bc045b3844684e12d')
sha256sums_aarch64=('ccf6f15fff615aee691ce1e438c91e3855c4d8f24cd25cc3f05be8d8af6a821a')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rota_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="rota_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/rota" "${pkgdir}/usr/bin/rota"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
