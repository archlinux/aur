# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ledgerforge-bin
pkgver=1.1.0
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
sha256sums_x86_64=('ea53ed301df4d6997210e2361e184cddb9484b22d2c889d89af2cda134e5e219')
sha256sums_aarch64=('5ca2a7622dc33f587a2841f9f5e913d32b4c6287ea73a6dc9290fe378e07e426')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="ledgerforge_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="ledgerforge_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/ledgerforge" "${pkgdir}/usr/bin/ledgerforge"
  install -Dm755 "${_dir}/ledgerforge-mcp" "${pkgdir}/usr/bin/ledgerforge-mcp"
  install -Dm644 "${_dir}/LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
