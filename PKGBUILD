# Maintainer: nuggocto <https://github.com/nuggocto>

pkgname=kelou-bin
pkgver=1.0.3
pkgrel=1
pkgdesc='Local Pomodoro timer for the terminal with a Waybar module'
arch=('x86_64')
url='https://github.com/nuggocto/kelou'
license=('Apache-2.0')
depends=('glibc' 'sqlite')
optdepends=('xdg-terminal-exec: open Kelou from the bar with kelou open')
provides=('kelou')
conflicts=('kelou')
options=('!debug' '!strip')
source=("kelou-${pkgver}-${CARCH}-linux.tar.gz::${url}/releases/download/v${pkgver}/kelou-${pkgver}-${CARCH}-linux.tar.gz")
sha256sums=('d3ceacdf6f202a3969bdd2ed2b465c7a32edc5bd797fb1419ef6c137914c965b')

package() {
  cd "${srcdir}/kelou-${pkgver}-${CARCH}-linux"
  install -Dm755 kelou "${pkgdir}/usr/bin/kelou"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/kelou/README.md"
}
