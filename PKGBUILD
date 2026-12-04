# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=compozy-bin
pkgver=0.8.3
pkgrel=1
pkgdesc="An operating system for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/compozy/compozy"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/compozy_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/compozy_linux_arm64.tar.gz")
sha256sums_x86_64=('da778fbb4da56a9b4658af763c4f2b58affab958db1d14afebd7ecf38de2bd94')
sha256sums_aarch64=('43ea476b229958d5c2817357fda4f92f175734a974fe53a2cf6398db12449a60')

package() {
  install -Dm755 "compozy" "${pkgdir}/usr/bin/compozy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
