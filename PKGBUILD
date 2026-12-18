# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tagpr-bin
pkgver=1.22.1
pkgrel=1
pkgdesc="Create release pull requests and tag them when merged"
arch=('x86_64' 'aarch64')
url="https://github.com/Songmu/tagpr"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tagpr_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tagpr_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('1b54f4e835b65d6f792081526deeaece4353ce3cdb8b396d89648ac62d54b8ed')
sha256sums_aarch64=('79e9d8c1a335a741e5f3146a391766c8f22b060e69de461d37e294e600b0cc44')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="tagpr_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="tagpr_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/tagpr" "${pkgdir}/usr/bin/tagpr"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
