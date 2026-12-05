# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=muximux-bin
_pkgname=muximux
pkgver=3.7.4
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
sha256sums_x86_64=('20623f410178f91dcc9cfcff7e889f7c0beb45e3382e0ceb30f99863be776a4a')
sha256sums_aarch64=('65d227d03a9ff0f9153a23a127bcb04ca2ef3eef832a013f660430eb3998fc7a')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/muximux"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
