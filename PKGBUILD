# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=govctl-bin
pkgver=0.24.0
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
sha256sums_x86_64=('396e70850f7424dc6c6e2185cc5adf023fb13de3b37eb2843923aed01f73e557')
sha256sums_aarch64=('ce7fd37b6da9f42ed5e5e4ef412e3907ba00763466726d3798faf0ef3f99bd1a')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="govctl-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="govctl-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/govctl" "${pkgdir}/usr/bin/govctl"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
