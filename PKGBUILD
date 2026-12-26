# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ledgerforge-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="Ledger for AI-native money movement"
arch=('x86_64' 'aarch64')
url="https://github.com/devaccuracy/ledgerforge"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ledgerforge_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ledgerforge_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('5f3dcfbf6053a3feccbb8306364bc6679687bffd229f2a7c7a63d6a646689fca')
sha256sums_aarch64=('f3ef46454110982c0f712a262e4f455d54f53c3432058adcdf66d3b1a88ae62f')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="ledgerforge_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="ledgerforge_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/ledgerforge" "${pkgdir}/usr/bin/ledgerforge"
  install -Dm644 "${_dir}/LICENSE" "${_dir}/NOTICE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  cp -r --no-preserve=ownership "${_dir}/licenses" "${pkgdir}/usr/share/licenses/${pkgname}/third-party"
}
