# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=govctl-bin
pkgver=0.25.1
pkgrel=1
pkgdesc="Governance harness for AI coding"
arch=('x86_64' 'aarch64')
url="https://github.com/govctl-org/govctl"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/govctl-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/govctl-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('d1df772c525499bd64525f39a5e21dfb7da4e6a7ff8cf55ec939879a09b4ffed')
sha256sums_aarch64=('37298555ae09deb79cebc4eb6a76ac7200a3ecdb79b6a9218ca037669c2eda0d')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="govctl-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="govctl-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/govctl" "${pkgdir}/usr/bin/govctl"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
