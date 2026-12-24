# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=noodle-rest-bin
pkgver=1.1.3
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
sha256sums_x86_64=('4f6334c2a05973991cd3ce8152c8889e819d9a3a4ac559a97ad162708d9f0bc2')
sha256sums_aarch64=('b09107d5882ef8397774c2e3c28311eb8586429b2af9b55520bac3ccff40edb6')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/noodle"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
