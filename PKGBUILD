# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reminal-bin
pkgver=3.22.34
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
sha256sums_x86_64=('8341a3a287e11ed1f7e85741ad36d1c8c36d6e33e7eb117d2ddf4c0a2e44722f')
sha256sums_aarch64=('6a94f071b90e8d88d74aa6c76f4645fd64390d0c6eaa727d91fc7a34fc55e816')

package() {
  install -Dm755 "reminal" "${pkgdir}/usr/bin/reminal"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
