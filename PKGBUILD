# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rota-bin
pkgver=2.4.0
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
sha256sums_x86_64=('01a36cca56e5a75e41e7bc2775009e68049e743b2a80cab70518be64df40e3e0')
sha256sums_aarch64=('5ebde7422a19f46411468459e54e4db337f4e2b691e9dc37c593bf3999dcc622')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rota_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="rota_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/rota" "${pkgdir}/usr/bin/rota"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
