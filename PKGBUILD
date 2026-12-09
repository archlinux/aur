# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=akena-watch-bin
pkgver=1.5.1
pkgrel=1
pkgdesc="Uptime monitor in a single static binary without Docker"
arch=('x86_64' 'aarch64')
url="https://github.com/xic17/akena-watch"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/xic17/akena-watch/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/akena-watch-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/akena-watch-linux-arm64")
sha256sums=('940b6b2941857176e66d2bb8baac0fc9aa8a1f6c1c3c11232d1bc9f6ef6a183b')
sha256sums_x86_64=('df0f66eef8fb63f8ba46d66a2739c0635b86fd013484cb05e2cd0a9d96947760')
sha256sums_aarch64=('5de44288c2da567a2d3daff81dcd2c166d273c0f9495bddda14101c518a60e46')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/akena-watch"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
