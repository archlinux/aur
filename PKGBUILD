# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=muximux-bin
_pkgname=muximux
pkgver=3.7.7
pkgrel=1
pkgdesc="Self-hosted homelab dashboard with an optional built-in reverse proxy"
arch=('x86_64' 'aarch64')
url="https://github.com/mescon/muximux"
license=('GPL-2.0-only')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/mescon/muximux/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/muximux-linux-amd64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/muximux-linux-arm64")
sha256sums=('6790724a5d2683040c658c4db4bd5e2be5005c4c569e258093450610a2c15f35')
sha256sums_x86_64=('0e9c80adc1dda7ec6da5213f44f14671fd01d53469472cabbcdeddb20b42f566')
sha256sums_aarch64=('43424c4bca14dde3d5308981521b6e943071075685f1f247b5b283b3fd961a76')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/muximux"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
