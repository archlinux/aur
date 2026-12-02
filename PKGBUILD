# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rsc8-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="CHIP-8 emulator for the terminal"
arch=('x86_64')
url="https://github.com/jerryshell/rsc8"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/jerryshell/rsc8/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rsc8_tui-Linux-musl-x86_64.tar.gz")
sha256sums=('1773a60967d264903ca1be56b5aba7a51971655f6d4d7068c16da323060a2103')
sha256sums_x86_64=('28d0642337dc317e4a409564ed26840acae3fd4dea4d573e901216029ccba0b9')

package() {
  install -Dm755 rsc8_tui "${pkgdir}/usr/bin/rsc8_tui"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}
