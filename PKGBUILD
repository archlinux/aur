# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agent-purge-bin
pkgver=0.2.49
pkgrel=1
pkgdesc="One persona, many coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/ZiChuanLan/agent-purge"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/agent-purge-${pkgver}-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/agent-purge-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('03803f0ffbdf1ed94175aa996e1d2cb28d99717cc06e8ad2fe3a985d95f20c37')
sha256sums_aarch64=('9dee24c6deb61e1e2c72b45faa805c407d09a47f7896e85b69b547886aca9c70')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="agent-purge-${pkgver}-linux-x64" ;;
    aarch64) _dir="agent-purge-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/agent-purge" "${pkgdir}/usr/bin/agent-purge"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
