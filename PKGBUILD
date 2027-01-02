# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rota-bin
pkgver=3.2.1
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
sha256sums_x86_64=('fc59a11dc8465098459374ebf48c9a9211c48750d9bf9a4721b81e5796a37feb')
sha256sums_aarch64=('5c2375aa4491a6732140bf8c0c9f3713f7f8f90a76c7ba6b5c4fd6fe5c56f72f')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rota_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="rota_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/rota" "${pkgdir}/usr/bin/rota"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
