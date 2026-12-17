# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kodama-bin
pkgver=1.4.2
pkgrel=1
pkgdesc="Typst-friendly static Zettelkasten site generator"
arch=('x86_64' 'aarch64')
url="https://github.com/kodama-community/kodama"
license=('GPL-3.0-only')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/kodama-community/kodama/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kodama-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kodama-v${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums=('8b1ba204bb69a0ade2bfcf65ef294a920f6bb361b317dba43c7ef29d96332b9b')
sha256sums_x86_64=('f32f9f7a329bb9287e7138c670c497ba148ab658652d17f3639772999bae365a')
sha256sums_aarch64=('979bf7fb5f9428b0e8b7cdad491cc48c37068a941e69f2d3a2bf163ea5c6bbaf')

package() {
  install -Dm755 "kodama" "${pkgdir}/usr/bin/kodama"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
