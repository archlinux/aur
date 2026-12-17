# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=opensoho-bin
pkgver=0.16.1
pkgrel=1
pkgdesc="Manage a small number of OpenWrt devices"
arch=('x86_64' 'aarch64')
url="https://github.com/rubenbe/opensoho"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/opensoho_${pkgver}_linux_amd64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/opensoho_${pkgver}_linux_arm64.zip")
sha256sums_x86_64=('1f0d8ec048a6e1889a80f2f8fb1706a225805486c97935b84875ac52e8413275')
sha256sums_aarch64=('d603d4256aac4c33fb49cd03785499a363e5be9ef06b03cf48770d60ff6070d8')

package() {
  install -Dm755 "opensoho" "${pkgdir}/usr/bin/opensoho"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
