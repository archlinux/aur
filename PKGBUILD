# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gameap-bin
pkgver=4.5.11
pkgrel=1
pkgdesc="Game server management panel"
arch=('x86_64' 'aarch64')
url="https://github.com/gameap/gameap"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/gameap/gameap/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gameap-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gameap-v${pkgver}-linux-arm64.tar.gz")
sha256sums=('97fabb1339d5d2ce08fe77cdc0bd86b606d831073a003aee8cfab0230a472927')
sha256sums_x86_64=('40b794c9a9db118b7b1261d76b2e087cc5d8dfb01c4c6951a1a9dfd43d4a39cc')
sha256sums_aarch64=('cffc7793e4ccb494f9884cca50b0ebf92a90fbb0b6edc6c83799cd4b51e1fbb2')

package() {
  install -Dm755 "gameap" "${pkgdir}/usr/bin/gameap"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
