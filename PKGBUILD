# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openagentd-bin
pkgver=3.67.0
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
sha256sums_x86_64=('01e0a85b9b0b2b6e0a1bb495892e251ed68d0824f0ce8f8ee09b0bbb04a42fcd')
sha256sums_aarch64=('92db8deda8bc2ad7abbe5a4b091ae87c9fcd36af7f9d258fc4a2faf76c86ba8e')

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
