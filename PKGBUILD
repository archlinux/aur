# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=terminal-space-program-bin
pkgver=0.71.0
pkgrel=1
pkgdesc="Terminal orbital-mechanics rocket simulator"
arch=('x86_64' 'aarch64')
url="https://github.com/jasonfen/terminal-space-program"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/terminal-space-program-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/terminal-space-program-linux-arm64.tar.gz")
sha256sums_x86_64=('73fceaa4535b80fdbbf1d9a39dd3800740c4105ac0d71582d99c4bebab3b9f9d')
sha256sums_aarch64=('38b08c829301a704183e26400257c81c758702f36b1b9c4b70e4a7b14d9e7695')

package() {
  install -Dm755 "terminal-space-program" "${pkgdir}/usr/bin/terminal-space-program"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
