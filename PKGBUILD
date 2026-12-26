# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=chat-tails-bin
pkgver=0.3.1
pkgrel=1
pkgdesc="Chat server backed by Tailscale"
arch=('x86_64' 'aarch64')
url="https://github.com/bscott/chat-tails"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/bscott/chat-tails/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/chat-tails-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/chat-tails-linux-arm64")
sha256sums=('faf83f923152d51e78985749324b2a833e333b48bfbc7c97b7d22d4f51476d8c')
sha256sums_x86_64=('ee8c6bc143b8b268f4b7663e1506fdf9328557997efd7f9dc325833028ad7b90')
sha256sums_aarch64=('a9ef9da22fbb432ef2c16cbffa7d72ef3f4f85946bb8a2c91e1fae11c7c5833b')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/chat-tails"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
