# Maintainer: Fardad Hamvar <fardad.hamvar.dev@gmail.com>
pkgname=my-perfect-zsh
pkgver=0.1.25
pkgrel=1
pkgdesc='Bootstrap installer for the My Perfect ZSH configuration'
arch=('any')
url='https://github.com/GFardad/my-perfect-zsh'
license=('MIT')
depends=('bash' 'git' 'zsh')
source=("my-perfect-zsh" "LICENSE")
sha256sums=('fea8a24347b76d444e5e4d059823710e18d6ce9811f8af7b86b5cd08e4298441' '2b7169f1b8f4b6755ac94cc2c8379fb00501e6ed320c2433e43d0f1cf340901d')

package() {
  install -Dm755 "$srcdir/my-perfect-zsh" "$pkgdir/usr/bin/my-perfect-zsh"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
