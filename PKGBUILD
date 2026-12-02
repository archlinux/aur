# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ypm-bin
pkgver=0.14.0
pkgrel=1
pkgdesc="Terminal player for NetEase Cloud Music with cover art, lyrics and a spectrum view"
arch=('x86_64')
url="https://github.com/nagi-studio/Yokaze"
license=('MIT')
depends=('alsa-lib' 'glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/nagi-studio/Yokaze/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/ypm-linux-x64")
sha256sums=('39dc6dd193027581b582051b88b243ace45a793286c4f48b1fff070ab1f21191')
sha256sums_x86_64=('76ad51a0090cbf4bc5917d1e6b1471114172afd0f8991d7c9c6488cd4ccd423b')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/ypm"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
