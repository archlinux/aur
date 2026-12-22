# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=discrawl-bin
pkgver=0.25.0
pkgrel=1
pkgdesc="Discord command-line client with a SQLite backend"
arch=('x86_64' 'aarch64')
url="https://github.com/openclaw/discrawl"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/discrawl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/discrawl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('bb97168c00a3272dbe39e59d9177ff41392cb6bb42c5c5205c25f36c48bfba28')
sha256sums_aarch64=('e0e5d9e14090f10f118eedf74cf78972523ec653204b80620d513deb377fd71c')

package() {
  install -Dm755 "./discrawl" "${pkgdir}/usr/bin/discrawl"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
