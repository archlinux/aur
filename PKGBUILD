# Maintainer: levinion <levinnion@gmail.com>
pkgname=fzfmenu-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="An application launcher based on fzf"
url="https://github.com/levinion/fzfmenu"
arch=('x86_64')
license=('GPL-3.0-only')
depends=('fzf')
provides=('fzfmenu')
conflicts=('fzfmenu')
source=("https://github.com/levinion/fzfmenu/releases/download/v${pkgver}/fzfmenu-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('97dda155ecdba9f6ffb52c13322d73f90cd77b130002260007620c903a20a4b1')

package() {
  install -Dm755 "fzfmenu" "$pkgdir/usr/bin/fzfmenu"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
