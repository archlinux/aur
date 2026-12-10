# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=discrawl-bin
pkgver=0.23.0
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
sha256sums_x86_64=('d0060802816ae07d57de76d1e9d8246ee4050b7701bfd5f686d4430a3fdbc129')
sha256sums_aarch64=('9c0ecb7aa5a350e9f74c984a286dc9cba24e39690c672d6661b8ede0ee449d68')

package() {
  install -Dm755 "./discrawl" "${pkgdir}/usr/bin/discrawl"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
