# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=autopulse-bin
pkgver=2.2.0
pkgrel=1
pkgdesc="Update Plex, Jellyfin and other media servers from Sonarr and Radarr notifications"
arch=('x86_64' 'aarch64')
url="https://github.com/dan-online/autopulse"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/dan-online/autopulse/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/autopulse-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/autopulse-aarch64-unknown-linux-musl.tar.gz")
sha256sums=('f81a86b7bab42f2596d02465fc98977cf32b396535ff6d0cd180bdfafc230581')
sha256sums_x86_64=('4987a38f402237eb34974f6a086373a489cef443f1542160505e30203e2d1d3e')
sha256sums_aarch64=('4984e9f4aeb27a8b4806fd5eb86201ba0d647807d0341282a776c041d5a3a99f')

package() {
  install -Dm755 "autopulse" "${pkgdir}/usr/bin/autopulse"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
