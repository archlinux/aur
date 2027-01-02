# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mobius-bin
pkgver=0.26.1
pkgrel=1
pkgdesc="Hotline server"
arch=('x86_64' 'aarch64')
url="https://github.com/jhalter/mobius"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mobius_server_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mobius_server_Linux_arm64.tar.gz")
sha256sums_x86_64=('6e79649bb8016bd265adc51c9c271a2569eac0d3b99c52ab1a43e1a1a0b42c21')
sha256sums_aarch64=('f22f55199a7f7d48804808797641e7221dba6fda30253536bc0ff645f1372369')

package() {
  install -Dm755 "mobius-hotline-server" "${pkgdir}/usr/bin/mobius-hotline-server"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
