# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zaparoo-core-bin
pkgver=2.26.0
pkgrel=1
pkgdesc="Core service for Zaparoo"
arch=('x86_64' 'aarch64')
url="https://github.com/ZaparooProject/zaparoo-core"
license=('GPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zaparoo-linux_amd64-${pkgver}.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zaparoo-linux_arm64-${pkgver}.tar.gz")
sha256sums_x86_64=('6307cc9d9ef9e2561cb9da54c6e5cd186979f5b0c1aa96e65129681c1e3f47ae')
sha256sums_aarch64=('c5f4fcb955260ecebe26dec795deb44295cfbac40ead0d8743fea370217899e2')

package() {
  install -Dm755 "zaparoo" "${pkgdir}/usr/bin/zaparoo"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
