# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openagentd-bin
pkgver=3.64.0
pkgrel=1
pkgdesc="Local coding agent with a desktop app"
arch=('x86_64' 'aarch64')
url="https://github.com/lthoangg/OpenAgentd"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/openagentd-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/openagentd-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('f545d7a9d9fe78463284660cc77cbc26df65e9fa5d49c064a360db6be73bccde')
sha256sums_aarch64=('a96300fa28b1e06197856f1d1cc93a88bbed163fe4c61c29bf7b0ef4e5bc3cd0')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="." ;;
    aarch64) _dir="." ;;
  esac
  install -Dm755 "${_dir}/openagentd" "${pkgdir}/usr/bin/openagentd"
  install -Dm755 "${_dir}/agentd" "${pkgdir}/usr/bin/agentd"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
