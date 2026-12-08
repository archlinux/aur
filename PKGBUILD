# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reminal-bin
pkgver=3.22.44
pkgrel=1
pkgdesc="Access the windows, desktops and terminals of your machines from any browser"
arch=('x86_64' 'aarch64')
url="https://github.com/harshalgajjar/Reminal"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/harshalgajjar/Reminal/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/reminal_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/reminal_${pkgver}_linux_arm64.tar.gz")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('6e7efb08b2a95ec793a1050e88eb4b4047eb5518e1a9351a4d58b799fe42c841')
sha256sums_aarch64=('148b2ce1e04a6588516d4fad10f0a33b7a629db4c8bfb1d266873a8e18b44f60')

package() {
  install -Dm755 "reminal" "${pkgdir}/usr/bin/reminal"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
