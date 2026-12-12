# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=prux-bin
pkgver=1.9.0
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
sha256sums_x86_64=('272fd410848f3b6ebdaf7476b32593146ce3cd5a2ad6ff5d216e60c1b43f5124')

package() {
  install -Dm755 "prux" "${pkgdir}/usr/bin/prux"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
