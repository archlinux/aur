# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=notcrawl-bin
pkgver=0.6.15
pkgrel=1
pkgdesc="Local-first Notion crawler into SQLite and Markdown"
arch=('x86_64' 'aarch64')
url="https://github.com/openclaw/notcrawl"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/notcrawl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/notcrawl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('2f3fd3f47eb960b1f9b42b6268bafcb56f057f2457e2145e454b98f504c23b43')
sha256sums_aarch64=('1835871cb6ba3328f0af3a5f40ccb61a679962691c8144ea22b5e28a1922e36b')

package() {
  install -Dm755 "./notcrawl" "${pkgdir}/usr/bin/notcrawl"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
