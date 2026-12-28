# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gymmane-bin
pkgver=2.10.0
pkgrel=1
pkgdesc="Offline gym log for Android"
arch=('x86_64' 'aarch64')
url="https://github.com/InlitX/GymMane"
license=('GPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/InlitX/GymMane/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gymmane-selfhost-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gymmane-selfhost-linux-arm64.tar.gz")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('e1c37eea5fdfbd3092e97df988265e6e861584e6d57725999b2db2b53dca9374')
sha256sums_aarch64=('91a095b261567996d260d7a41c68947efd4a11dd53e2a4fc5fc1bfbd1e85758e')

package() {
  install -Dm755 "gymmane/gymmane-server" "${pkgdir}/usr/bin/gymmane-server"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
