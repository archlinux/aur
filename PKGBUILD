# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=prux-bin
pkgver=1.10.0
pkgrel=1
pkgdesc="Minimal terminal coding agent"
arch=('x86_64')
url="https://github.com/heng30/prux"
license=('MIT')
depends=('glibc' 'libgcc' 'libxcb' 'libxkbcommon' 'wayland')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/heng30/prux/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/prux-v${pkgver}-x86_64-linux.tar.gz")
sha256sums=('9b0c775c7778083fb9066eb13a9c4c83259f5a0bf6bc578da2cc72b7af885a29')
sha256sums_x86_64=('da04e43d13e1562232236145252375bcbe3803a6db45f721f21c6e4db1a37745')

package() {
  install -Dm755 "prux" "${pkgdir}/usr/bin/prux"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
