# Maintainer: nuggocto <https://github.com/nuggocto>

pkgname=kelou-bin
pkgver=0.2.2
pkgrel=1
pkgdesc='Local Pomodoro timer for the terminal with a Waybar module'
arch=('x86_64')
url='https://github.com/nuggocto/kelou'
license=('Apache-2.0')
depends=('glibc' 'sqlite')
optdepends=('xdg-terminal-exec: open Kelou from the bar with kelou open')
provides=('kelou')
conflicts=('kelou')
options=('!debug')
source=("kelou-${pkgver}-${CARCH}-linux.tar.gz::${url}/releases/download/v${pkgver}/kelou-${pkgver}-${CARCH}-linux.tar.gz")
sha256sums=('51dfdd2cab43f461811505ae2b8ea1723d889f073212d1ff182c00c8baab5718')

package() {
  cd "${srcdir}/kelou-${pkgver}-${CARCH}-linux"
  install -Dm755 kelou "${pkgdir}/usr/bin/kelou"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/kelou/README.md"
}
