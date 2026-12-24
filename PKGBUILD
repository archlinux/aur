# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=faynosync-bin
pkgver=2.13.1
pkgrel=1
pkgdesc="Self-hosted update server for desktop apps"
arch=('x86_64' 'aarch64')
url="https://github.com/ku9nov/faynoSync"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/faynoSync_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/faynoSync_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('c42ecf339cee545bb5ea741c5ffe7fe8ce93aef16e47e90053d3cc2d7259c207')
sha256sums_aarch64=('e3a772c0104c1b00514a4e40946c745b703da6adeaf4e8eb8890cbc0fc524e75')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="faynoSync_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="faynoSync_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/faynoSync" "${pkgdir}/usr/bin/faynoSync"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
