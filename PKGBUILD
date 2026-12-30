# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=freesbc-bin
pkgver=0.10.1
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
sha256sums_x86_64=('f89d833cba7d5234e2f67dd4cdf7b863b2ed1051b48524124cd096e3b4690ab4')
sha256sums_aarch64=('3f090b9aeafa096719fbf1330e3ae18d761d70837ce54306ff584fa24ed97b67')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="freesbc_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="freesbc_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/freesbc" "${pkgdir}/usr/bin/freesbc"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
