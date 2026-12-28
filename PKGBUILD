# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=herdr-file-viewer-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="Git-aware read-only file viewer for Rex and herdr"
arch=('x86_64')
url="https://github.com/smarzban/file-viewer"
license=('MIT')
provides=("${pkgname%-bin}" 'file-viewer')
conflicts=("${pkgname%-bin}" 'file-viewer')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/smarzban/file-viewer/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/file-viewer-x86_64-unknown-linux-musl")
sha256sums=('bd3074a1f3334de588ab22f748cbe5976faab1f66fdac58dd8e964c9f4a5a79a')
sha256sums_x86_64=('19c7b7e54de3576a1eb632e06b90717c78193bebca156977845989f219c58d13')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/file-viewer"
  # Upstream renamed the command; keep the old name working.
  ln -s file-viewer "${pkgdir}/usr/bin/herdr-file-viewer"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
