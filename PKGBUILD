# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=notcrawl-bin
pkgver=0.7.2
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
sha256sums_x86_64=('3fa50997f584fce428f8c2fe18c6ca8c649970ad9d7dae15ec1fea463bc39fd8')
sha256sums_aarch64=('957f08160a293db246ffae7e64582bf798f01a4e914217365fc5effb270a877b')

package() {
  install -Dm755 "./notcrawl" "${pkgdir}/usr/bin/notcrawl"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
