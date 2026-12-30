# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=droidline-bin
pkgver=0.1.14
pkgrel=1
pkgdesc="Android automation from code"
arch=('x86_64' 'aarch64')
url="https://github.com/KnifeLemon/Droidline"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/droidline_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/droidline_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('fd2846b76072605a631fd94afc4a6ae80ef86505e9aadd0f4bca5eaa530b91bc')
sha256sums_aarch64=('2ae0daef468ff9aacb1e3399bebb1f2b63f6c33c456295c246a0022d96721328')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="droidline_${pkgver}_linux_amd64" ;;
    aarch64) _dir="droidline_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/droidline-fakephone" "${pkgdir}/usr/bin/droidline-fakephone"
  install -Dm755 "${_dir}/droidline-relay" "${pkgdir}/usr/bin/droidline-relay"
  install -Dm755 "${_dir}/droidline" "${pkgdir}/usr/bin/droidline"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
