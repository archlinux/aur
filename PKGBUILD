# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=subwave-bin
pkgver=1.40.0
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
sha256sums_x86_64=('4c97f3a9fef952b2fc9511a24f39bb59976b42e3c41cb367f960f4c25a03fffc')
sha256sums_aarch64=('bba99e75914edc1f4cff893fb36c9999e02aef12d26066f2511a4a0a447e077e')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/subwave"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
