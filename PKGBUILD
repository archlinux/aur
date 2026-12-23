# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=noodle-rest-bin
pkgver=1.1.2
pkgrel=1
pkgdesc="REST client where the repository is the workspace"
arch=('x86_64' 'aarch64')
url="https://github.com/noodle-rest/noodle"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'noodle-bin')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/noodle-rest/noodle/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/noodle-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/noodle-linux-arm64")
sha256sums=('fcf353912854f70ba3768b3755a934d16b8cbc98ed183cc1e8124639b179ef01')
sha256sums_x86_64=('6067f64f01bd20bf0fed08840f907a4feab8f94aa8171d0375eae3c5b68f8268')
sha256sums_aarch64=('5c6e9e3c1b2d165f4a64c8249938d64adcfe590100539a98f1985de64e0cd02d')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/noodle"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
