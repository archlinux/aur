# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=poenskelisten-bin
pkgver=2.8.0
pkgrel=1
pkgdesc="Self-hosted wishlist sharing and gift coordination"
arch=('x86_64' 'aarch64')
url="https://github.com/aunefyren/poenskelisten"
license=('GPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/poenskelisten-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/poenskelisten-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('641e60effd3ad496d43be53aefce03059268df483b0923f7d2720dfb29125de3')
sha256sums_aarch64=('4b154485b3723de9dff9c18924c7d1595863b72a5dfd01d396d0932886cc3a9a')

package() {
  install -Dm755 "poenskelisten" "${pkgdir}/usr/bin/poenskelisten"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
