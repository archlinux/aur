# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=traefik-kop-bin
pkgver=0.22.0
pkgrel=1
pkgdesc="Docker to Redis to Traefik service discovery agent"
arch=('x86_64' 'aarch64')
url="https://github.com/jittering/traefik-kop"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/traefik-kop_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/traefik-kop_linux_arm64.tar.gz")
sha256sums_x86_64=('e577a958b0d738b500e63629f2c93ced7a99390cbe766e389af1eb464f5734f0')
sha256sums_aarch64=('1c1d65d1e67dbf1917a6b70274addad95f2f00b9b408c555cadb2017d72d39b2')

package() {
  install -Dm755 "traefik-kop" "${pkgdir}/usr/bin/traefik-kop"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
