# Maintainer: Sheyiyuan <sheyiyuantan90@qq.com>
pkgname=zero-beat-bin
pkgver=0.7.2
pkgrel=1
pkgdesc="Terminal music player for NetEase Cloud Music and Bilibili (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/Sheyiyuan/zero-beat"
license=('AGPL-3.0-only')
depends=('ffmpeg' 'alsa-lib' 'libpulse')
provides=('zero-beat')
conflicts=('zero-beat' 'zero-beat-git')
options=('!strip' '!debug')
source_x86_64=("zero_${pkgver}_linux_amd64.tar.gz::${url}/releases/download/v${pkgver}/zero_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("zero_${pkgver}_linux_arm64.tar.gz::${url}/releases/download/v${pkgver}/zero_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('9d3a57ac0925a30e7b4410e444d5f04ad6516bcc486b35bed9b85ec858b77025')
sha256sums_aarch64=('59ba70daff4974b53528b0c593cfc3859b6e67e2b81a02ce1dc62191d91420a7')

package() {
  install -Dm755 "${srcdir}/zero" "${pkgdir}/usr/bin/zero"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -d "${pkgdir}/usr/share/doc/${pkgname}"
  install -m644 "${srcdir}/README.md" "${srcdir}/THIRD_PARTY_NOTICES.md" \
    "${pkgdir}/usr/share/doc/${pkgname}/"
}
