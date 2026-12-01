# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=leaker-bin
pkgver=1.9.2
pkgrel=1
pkgdesc="Passive leak enumeration tool"
arch=('x86_64' 'aarch64')
url="https://github.com/vflame6/leaker"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/leaker_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/leaker_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('698751eb15feb5b45f12133491cbbb07818a2b4983e3464891e2c49187403baa')
sha256sums_aarch64=('5965f002b3b6b8ed504f76facab9356c0455e07afb380ef061718298421faa4b')

package() {
  install -Dm755 "leaker" "${pkgdir}/usr/bin/leaker"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
