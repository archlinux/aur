# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gymmane-bin
pkgver=2.11.0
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
sha256sums_x86_64=('1dd3ae31369437414ab4ca9adc25629592775039a0d7f63427852ef509397b40')
sha256sums_aarch64=('417a5ffa8fd41970623fbed1ba515ceae731e1536ac6b1575f6c491830da7b4a')

package() {
  install -Dm755 "gymmane/gymmane-server" "${pkgdir}/usr/bin/gymmane-server"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
