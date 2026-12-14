# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=econumo-bin
pkgver=1.9.0
pkgrel=1
pkgdesc="Personal and family budgeting app with multi-currency support"
arch=('x86_64' 'aarch64')
url="https://github.com/econumo/econumo"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/econumo/econumo/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/econumo-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/econumo-linux-arm64")
sha256sums=('4b2b4190ca6c35ffeab5904b22dce04805237196e9d381a365bc3c510c01d402')
sha256sums_x86_64=('dd2d74367179b6c7f967ce8cf732541db7f29dda9e1c0d3db28fe77332c3ff95')
sha256sums_aarch64=('2953709a23047a635f9cac165379e5b704b27dbdf8d7dfe38e62919d8202f78b')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/econumo"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
