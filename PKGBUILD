# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ask4me-bin
pkgver=0.3.1
pkgrel=1
pkgdesc="Human-in-the-loop requests for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/easychen/ask4me"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/easychen/ask4me/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/ask4me-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/ask4me-linux-arm64")
sha256sums=('998bc52372640f7fe4dc7d2ea11df43d60362b92145c0324d161240aa412463b')
sha256sums_x86_64=('81b1060cfc5c8e1595c9cd8b1f3dfc55eb3abc196a3bebf14b5df2a2d4d0eb55')
sha256sums_aarch64=('0fd78bc3a9da218d01313bb010f942e5d1bab1ce5d6a694e45bd985e2a9108cf')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/ask4me"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
