# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=uspto-cli-bin
pkgver=0.5.1
pkgrel=1
pkgdesc="Command-line client for the USPTO Open Data Portal API"
arch=('x86_64' 'aarch64')
url="https://github.com/smcronin/uspto-cli"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/uspto_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/uspto_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('45fcdf45f3d052485ee459d2da65cce33ec8f4b6b1a940336cd0b224cf10efe0')
sha256sums_aarch64=('2f081a34694107cf82b3d29634ad2e5d76bd0220545618421e70862a6f03ff9b')

package() {
  install -Dm755 "uspto" "${pkgdir}/usr/bin/uspto"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
