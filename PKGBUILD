# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dir2opds-bin
pkgver=1.12.3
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
sha256sums_x86_64=('7e7e86ca86f525d44c105276db8939e462ea0ebcca0473ab4f682caac98ab455')
sha256sums_aarch64=('f4c6693349aa4fd2c4ee74f9e47ca523236e23cbebc20f8c885f54b66afc3c06')

package() {
  install -Dm755 "dir2opds" "${pkgdir}/usr/bin/dir2opds"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
