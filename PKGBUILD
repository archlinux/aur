# Maintainer: Anand Pant

pkgname=tabex-bin
pkgver=0.0.60
pkgrel=1
pkgdesc="Tabex CLI for browser session, capture, and page inspection"
arch=('x86_64')
url="https://tabex.dev"
license=('LicenseRef-proprietary')
install="${pkgname}.install"
provides=('tabex')
conflicts=('tabex')

_asset="tabex_v${pkgver}_linux_amd64.tar.gz"
source=("https://github.com/shpitdev/pkgbuilds/releases/download/tabex-v${pkgver}/${_asset}")
sha256sums=('2b3a93549f804a5124a8082c1b52fa9929310e54abbf83296f5a080d1eadbb51')

package() {
  install -Dm755 "tabex_v${pkgver}_linux_amd64/tabex"     "${pkgdir}/usr/bin/tabex"
}
