# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tokless-bin
pkgver=1.0.29
pkgrel=1
pkgdesc="Set up coding agents with tools and unified instructions quickly"
arch=('x86_64' 'aarch64')
url="https://github.com/HoangP8/tokless"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/HoangP8/tokless/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/tokless-linux-x64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/tokless-linux-arm64")
sha256sums=('fc3da431c0e6225cc9f28425fa7b6f22b0f1e0a4a14821d2e600469643928a83')
sha256sums_x86_64=('8861b72fb272e86866aadf6d664b9194a5ce18f81f7b40ad96aeeeb0630cd634')
sha256sums_aarch64=('3e1966759ca7f9e6fb50eaf5dd7a2b3129b658264c5cefc12cc6edc878065fac')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/tokless"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
