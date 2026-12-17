# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=minimock-bin
pkgver=3.5.0
pkgrel=1
pkgdesc="Mock generation tool for Go"
arch=('x86_64' 'aarch64')
url="https://github.com/gojuno/minimock"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/minimock_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/minimock_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('1143c33ba7e27b67f48f060d480b6580a977d058943f215982262b5875b9efa1')
sha256sums_aarch64=('091363be770363a3714fda2dd9ac63a6fbf4392d6f97cf6a338f2143db9b53e1')

package() {
  install -Dm755 "minimock" "${pkgdir}/usr/bin/minimock"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
