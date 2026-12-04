# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agent-purge-bin
pkgver=0.2.40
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
sha256sums_x86_64=('703e4cf40b9e9bdc2ff79402099c62700fe66a57bdc8547d15c46a55a5709065')
sha256sums_aarch64=('b51c0d6280547f545e84aafa0adde6a2c5fa15e2bdd0a1dec25ea950bd8d9fed')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="agent-purge-${pkgver}-linux-x64" ;;
    aarch64) _dir="agent-purge-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/agent-purge" "${pkgdir}/usr/bin/agent-purge"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
