# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=muximux-bin
_pkgname=muximux
pkgver=3.7.6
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
sha256sums_x86_64=('277d343131845f4c0d473e9b6d18a4fe8ff79d8beae653e74819ba0749b65a92')
sha256sums_aarch64=('ad48cd01c350cf063f6739515af67d9422e24d49d0bf2d392250e1d1bccd12be')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/muximux"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
