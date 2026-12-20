# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=quil-bin
pkgver=1.105.1
pkgrel=1
pkgdesc="Terminal multiplexer that restores your workspace across reboots"
arch=('x86_64' 'aarch64')
url="https://github.com/artyomsv/quil"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/quil_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/quil_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('39b98985d0d60032e4b67cae758798b2ce253a30933c439de2e11c63b5393088')
sha256sums_aarch64=('1a2105c37ab546caa0dc1b7d2ec62a4f1d48ff19de8997a453017a076b2a1a04')

package() {
  install -Dm755 "quil" "${pkgdir}/usr/bin/quil"
  install -Dm755 "quild" "${pkgdir}/usr/bin/quild"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
