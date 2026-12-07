# Maintainer: Sheyiyuan <sheyiyuantan90@qq.com>
pkgname=zero-beat-bin
pkgver=0.7.1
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
sha256sums_x86_64=('3d655a7fea1e7d6122689df94f5262a4cac32eefe4c872d505ddea8cecea237b')
sha256sums_aarch64=('e3bc41f2abf94c3c2c3dab431ae76a7bedd73f1fc4358655b5439ba5050d6ac2')

package() {
  install -Dm755 "${srcdir}/zero" "${pkgdir}/usr/bin/zero"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -d "${pkgdir}/usr/share/doc/${pkgname}"
  install -m644 "${srcdir}/README.md" "${srcdir}/THIRD_PARTY_NOTICES.md" \
    "${pkgdir}/usr/share/doc/${pkgname}/"
}
