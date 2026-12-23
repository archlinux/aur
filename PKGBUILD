# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=discrawl-bin
pkgver=0.25.2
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
sha256sums_x86_64=('2eb7785fc57bc43c7a91af8d7cab26665beb15690400630ed00a7483f3d19b06')
sha256sums_aarch64=('026ca46e35a4f8aaf7504b0c5c54c5e47b33ffd6739eb4c71a37a0eea6a9f710')

package() {
  install -Dm755 "./discrawl" "${pkgdir}/usr/bin/discrawl"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
