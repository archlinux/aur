# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=freesbc-bin
pkgver=0.9.2
pkgrel=1
pkgdesc="SIP and WebRTC edge proxy and session border controller in one binary"
arch=('x86_64' 'aarch64')
url="https://github.com/rasonyang/freesbc"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/freesbc_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/freesbc_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('2e6cb57eeb3d2a6011743327ffb38646182a8cf1a00f548f926283c5a4d73189')
sha256sums_aarch64=('0c8ea28e8ef920d4fd2aba3274d4c98660a07f63ac85da9eaaa0d8c9441facd7')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="freesbc_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="freesbc_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/freesbc" "${pkgdir}/usr/bin/freesbc"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
