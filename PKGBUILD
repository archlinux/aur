# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kumo-bin
pkgver=0.35.0
pkgrel=1
pkgdesc="Lightweight AWS service emulator"
arch=('x86_64' 'aarch64')
url="https://github.com/sivchari/kumo"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kumo_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kumo_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('ec435816111fa7534a545c92508232c390648136d5c6af69bc0b4e8f997b38ab')
sha256sums_aarch64=('d36251630cb594714110f79d215d732add82d26c6e690c1100731e4a644f0cb6')

package() {
  install -Dm755 "kumo" "${pkgdir}/usr/bin/kumo"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
