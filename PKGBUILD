# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mobius-bin
pkgver=0.25.0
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
sha256sums_x86_64=('13baf9c74b2721ba785801626ab6e30b8cce2b54d7f926420c178d1598e48754')
sha256sums_aarch64=('5d141fb80fc382564aa59530bc141cf35431771f951ab205998644798cc2318b')

package() {
  install -Dm755 "mobius-hotline-server" "${pkgdir}/usr/bin/mobius-hotline-server"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
