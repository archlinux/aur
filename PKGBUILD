# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rota-bin
pkgver=3.0.2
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
sha256sums_x86_64=('f456aae7fb9f0af3f91470b2c11093c93f61bfa72a2b1cca2bc0cd4bd132c79b')
sha256sums_aarch64=('d5856cc0dc417f5b5bd66c42c185753e3a22258735fdc907024c95510c05885a')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rota_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="rota_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/rota" "${pkgdir}/usr/bin/rota"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
