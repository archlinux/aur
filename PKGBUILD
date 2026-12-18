# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wrapperr-bin
pkgver=3.4.1
pkgrel=1
pkgdesc="Summarize Plex statistics for a period in a web page"
arch=('x86_64' 'aarch64')
url="https://github.com/aunefyren/wrapperr"
license=('GPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/aunefyren/wrapperr/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/wrapperr--linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/wrapperr--linux-arm64.tar.gz")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('347444781128f446291bd7d7e4cf82cf93c7445d89be86c19257aad54cd879d5')
sha256sums_aarch64=('cade946853bbf1f8289232d467dc24efdcbe6a091dcfb5e5b17cfc59cfb4124a')

package() {
  install -Dm755 "wrapperr" "${pkgdir}/usr/bin/wrapperr"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
