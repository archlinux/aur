# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gituser-bin
_pkgname=gituser
pkgver=1.8.0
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
sha256sums_x86_64=('001feffcc0c490ab80b038ca5ba47f8c53b70fa92c17785ed0b360d944a1a50c')
sha256sums_aarch64=('fbbcb70b947cc7b204843ffebed9e167127504f62cc09568595b432840c8f31b')

package() {
  local _arch
  case "${CARCH}" in
    x86_64) _arch=amd64 ;;
    aarch64) _arch=arm64 ;;
  esac
  install -Dm755 "gituser-linux-${_arch}" "${pkgdir}/usr/bin/gituser"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
