# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=youta-bin
pkgver=1.26.0
pkgrel=1
pkgdesc="An audio player for YouTube, Yandex Music, podcasts, audiobooks, radio, and local files"
arch=('x86_64' 'aarch64')
url="https://github.com/vitaly-zdanevich/youta"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/vitaly-zdanevich/youta/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/youta-${pkgver}-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/youta-${pkgver}-linux-arm64")
sha256sums=('40c6322f9ff7ec63f0c23e61a7b9d0d72eb83ca27d468a4704539d6ffbe6e4d5')
sha256sums_x86_64=('68cb888943ec6a62ce8e2e450d9e3f573e11a0c27074d737dbfed57250ad1d3e')
sha256sums_aarch64=('6ff7d51363fe4d4349cba31b28908fa8544f45d57ac490afcf1dfb79677cfd34')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/youta"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
