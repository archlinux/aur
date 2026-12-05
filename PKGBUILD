# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=vexor-bin
_pkgname=vexor
pkgver=0.31.0
pkgrel=1
pkgdesc="Semantic search for files and code from the command line"
arch=('x86_64')
url="https://github.com/scarletkc/vexor"
license=('MIT')
depends=('glibc' 'zlib')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/scarletkc/vexor/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${url}/releases/download/v${pkgver}/vexor-${pkgver}-linux")
sha256sums=('c0fed300a465975b7d2e8606c564bd36290f33fd2109cd342e694bcaf401b0bf')
sha256sums_x86_64=('6db9ecede4ae20d31c2b20812efd4fd486d5075e9965118c4b7b0d3e65688c47')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
