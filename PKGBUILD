# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=stegodon-bin
pkgver=1.9.1
pkgrel=1
pkgdesc="Blogging platform you use over SSH"
arch=('x86_64' 'aarch64')
url="https://github.com/deemkeen/stegodon"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/stegodon_${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/stegodon_${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('0963028e62f8a8c9539a7df4ddf8b952b42847f9b31274a9a9c5c6576feade6a')
sha256sums_aarch64=('3ce7ca0122a660b80ccd50570de42ff30882eafc370b98ab180d0b7d0cb69a41')

package() {
  install -Dm755 "stegodon" "${pkgdir}/usr/bin/stegodon"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
