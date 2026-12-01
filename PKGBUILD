# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openagentd-bin
pkgver=3.65.0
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
sha256sums_x86_64=('d7de715d17f3e3c3a1908de0892e12645ed5c0a7d5270e5e7fb9c0c7c83b97c8')
sha256sums_aarch64=('8ae5cdd09e483f30b4a6bbd84cd6b3ca8447a6c7b4ec131db3904914ba45d142')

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
