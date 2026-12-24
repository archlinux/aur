# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=muxy-bin
pkgver=2.7.1
pkgrel=1
pkgdesc="Lightweight and Memory efficient terminal multiplexer"
arch=('x86_64' 'aarch64')
url="https://github.com/muxy-app/muxy"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/muxy-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/muxy-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('4d77e85af0c063c1047cd96ae19e46d31106e3a2ed48143c2ffedbff65d1895e')
sha256sums_aarch64=('60061683c177dc4a5aeec2cdb49813fdd71012491fb4f1c7c11988c6af0ad307')

package() {
  install -Dm755 "muxy" "${pkgdir}/usr/bin/muxy"
  install -Dm755 "muxy-server" "${pkgdir}/usr/bin/muxy-server"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
