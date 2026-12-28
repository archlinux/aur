# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dir2opds-bin
pkgver=1.13.0
pkgrel=2
pkgdesc="Self-hosted OPDS ebook server for any folder"
arch=('x86_64' 'aarch64')
url="https://github.com/dubyte/dir2opds"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dir2opds_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dir2opds_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('767c8f0af79ef688f41c32be53d1aa5781e1e8d267df85cd4f5856b7d770e0c0')
sha256sums_aarch64=('bb4e4da2a05c58e718ca2af067823e89ef8a5223eabd193077b88b7dcdcabcb1')

package() {
  install -Dm755 "dir2opds" "${pkgdir}/usr/bin/dir2opds"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" "CHANGELOG.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
