# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openagentd-bin
pkgver=4.1.0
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
sha256sums_x86_64=('5f1a3e5d076e0cbd4cdd7871c1107c3f7ba2aefcd6bfda331430e1271077c7e6')
sha256sums_aarch64=('92583ea84a3a931096c3a1b202d5d5440826d924647e53ea433dd976bb2e7db5')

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
