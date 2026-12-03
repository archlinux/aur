# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dir2opds-bin
pkgver=1.12.4
pkgrel=1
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
sha256sums_x86_64=('72af7b1c77401b2cf12bdee2fcdddde1c8f0cbde81da46ece3b402a4377b5119')
sha256sums_aarch64=('a96bc516292e2d12d282a9818ec6f3bc6f52a0171aa63553897a8ac12e770952')

package() {
  install -Dm755 "dir2opds" "${pkgdir}/usr/bin/dir2opds"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
