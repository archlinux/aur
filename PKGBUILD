# Maintainer: Sheyiyuan <sheyiyuantan90@qq.com>
pkgname=zero-beat-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="AI-native Linux music daemon, TUI, CLI, and MCP player for NetEase Cloud Music, Bilibili, and local library (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/Sheyiyuan/zero-beat"
license=('AGPL-3.0-only')
depends=('ffmpeg' 'alsa-lib' 'libpulse')
provides=('zero-beat')
conflicts=('zero-beat' 'zero-beat-git')
options=('!strip' '!debug')
source_x86_64=("zero_${pkgver}_linux_amd64.tar.gz::${url}/releases/download/v${pkgver}/zero_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("zero_${pkgver}_linux_arm64.tar.gz::${url}/releases/download/v${pkgver}/zero_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('f1cafea7b7cc6db8ff56c791f3eb1a0afe8c9d4e7dfc6b3aeec4562804a4ff76')
sha256sums_aarch64=('2597aec58941f044f1c0b4dc90c0b530baa87665aed823379ddcb022609c0bb8')

package() {
  install -Dm755 "${srcdir}/zero" "${pkgdir}/usr/bin/zero"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -d "${pkgdir}/usr/share/doc/${pkgname}"
  install -m644 "${srcdir}/README.md" "${srcdir}/THIRD_PARTY_NOTICES.md" \
    "${pkgdir}/usr/share/doc/${pkgname}/"
}
