# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gituser-bin
_pkgname=gituser
pkgver=1.9.3
pkgrel=1
pkgdesc="Switch between git accounts easily"
arch=('x86_64' 'aarch64')
url="https://github.com/lucasnevespereira/go-gituser"
license=('MIT')
depends=('glibc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/lucasnevespereira/go-gituser/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gituser-linux-amd64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gituser-linux-arm64.tar.gz")
sha256sums=('f463cbe85d6d584f92217834292b4a8f46681d97d06c36026c046f3b78bc7b74')
sha256sums_x86_64=('141e8117d92cd79c0253aaa07750ab9945a66dfebe1d54d0430e032247c63d92')
sha256sums_aarch64=('d808070b4be5dc632cc8b85f2673e8ce2131251416e9d8aa862f6eb1f58b75dc')

package() {
  local _arch
  case "${CARCH}" in
    x86_64) _arch=amd64 ;;
    aarch64) _arch=arm64 ;;
  esac
  install -Dm755 "gituser-linux-${_arch}" "${pkgdir}/usr/bin/gituser"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
