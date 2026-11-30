# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=old-man-yells-at-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="Make Abe yell at stuff"
arch=('x86_64' 'aarch64')
url="https://github.com/oncilla/old-man-yells-at"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/old-man-yells-at_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/old-man-yells-at_Linux_arm64.tar.gz")
sha256sums_x86_64=('a8bfb8a52c4a8f3d8985162f06ea3c716acf7bd56afd4ca4be49e6a17505c78c')
sha256sums_aarch64=('01b10f04ea429e0dd04b7396f33c8079f84cb75e57d9e3fa24ec4a3b76581fc9')

package() {
  install -Dm755 "old-man-yells-at" "${pkgdir}/usr/bin/old-man-yells-at"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
