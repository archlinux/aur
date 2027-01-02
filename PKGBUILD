# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=noodle-rest-bin
pkgver=1.2.0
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
sha256sums_x86_64=('42d8b509a579b43b54b15340fc061443c939b21d786991e336cea5065d974812')
sha256sums_aarch64=('cc52a5c0057a6e26ac04781669ac52672173d13d478be249750e736ea3e03746')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/noodle"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
