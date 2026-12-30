# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=subwave-bin
pkgver=1.41.0
pkgrel=1
pkgdesc="Personal internet radio: Agentic AI DJ"
arch=('x86_64' 'aarch64')
url="https://github.com/perminder-klair/subwave"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/perminder-klair/subwave/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/subwave-linux-x64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/subwave-linux-arm64")
sha256sums=('0735adbd0d3294cc8b3f498f345d22a3b605b9a5be6ddf28eebc6d96a62d3406')
sha256sums_x86_64=('16b512504225bc70e54f75241018493440d492f9eb5dca5b7ef6a3ddd7ded3ab')
sha256sums_aarch64=('4ea9b5247995e2933f77ad38416b5a0ba55d193f8fb52130d323b4721666f1ce')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/subwave"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
