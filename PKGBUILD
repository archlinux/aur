# Maintainer: Sheyiyuan <sheyiyuantan90@qq.com>
pkgname=zero-beat-bin
pkgver=0.8.0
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
sha256sums_x86_64=('bfc987cfa7a574db13b33882edfb62071f0b36aa1eb7f0eca647e828eab21ab7')
sha256sums_aarch64=('803e0c83b123c0db20f3e4fd46bf1967d9736c9f163abd95a582e873650997e9')

package() {
  install -Dm755 "${srcdir}/zero" "${pkgdir}/usr/bin/zero"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -d "${pkgdir}/usr/share/doc/${pkgname}"
  install -m644 "${srcdir}/README.md" "${srcdir}/THIRD_PARTY_NOTICES.md" \
    "${pkgdir}/usr/share/doc/${pkgname}/"
}
