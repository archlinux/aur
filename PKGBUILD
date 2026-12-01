# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=stoat-bin
pkgver=0.14.7
pkgrel=1
pkgdesc="The database client for people who don't leave the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/jxdones/stoat"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/stoat_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/stoat_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('210c0901c2ce843b6b8045a0337be4b126c1029ac23f98692a1c9b1b87f8510d')
sha256sums_aarch64=('80ddc0993c33283f646a655ee6107a6b71fd77bd08f3ca7614e682453c9209b2')

package() {
  install -Dm755 "stoat" "${pkgdir}/usr/bin/stoat"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
