# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ech0-bin
_pkgname=ech0
pkgver=6.0.1
pkgrel=1
pkgdesc="Self-hosted lightweight publishing platform for sharing short posts and ideas"
arch=('x86_64' 'aarch64')
url="https://github.com/lin-snow/ech0"
license=('AGPL-3.0-only')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/lin-snow/ech0/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ech0-linux-amd64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ech0-linux-arm64.tar.gz")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('563d9ad6a96d730c036da74561025f8ccd2bab1e7decc3841df57a91aa86ec59')
sha256sums_aarch64=('fe01223fe4488d1a4affabe122198af81bf69edfc4dfe3309dacb2cba251c851')

package() {
  local _arch
  case "${CARCH}" in
    x86_64) _arch=amd64 ;;
    aarch64) _arch=arm64 ;;
  esac
  install -Dm755 "ech0-linux-${_arch}" "${pkgdir}/usr/bin/ech0"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
