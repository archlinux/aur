# Maintainer: nuggocto <https://github.com/nuggocto>

pkgname=kelou-bin
pkgver=0.1.0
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
sha256sums=('2254fa7c0aa24b14ed70e5e15dd87c3621ead0ee08bbc4ec3a8566dca79e5830')

package() {
  cd "${srcdir}/kelou-${pkgver}-${CARCH}-linux"
  install -Dm755 kelou "${pkgdir}/usr/bin/kelou"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/kelou/README.md"
}
