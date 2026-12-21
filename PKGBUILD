# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=prux-bin
pkgver=1.10.1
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
sha256sums=('1fe9eafb86c1f1e6c0d4243d9a631457e58977fc36aa434d82c9acf531f4b600')
sha256sums_x86_64=('b433407b16b1fcf0ec0a6e6aef3350521b964c5263c5bd4a8bc7dc1af94377de')

package() {
  install -Dm755 "prux" "${pkgdir}/usr/bin/prux"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
