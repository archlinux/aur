# Maintainer: Fardad Hamvar <fardad.hamvar.dev@gmail.com>
pkgname=my-perfect-zsh
pkgver=0.1.27
pkgrel=1
pkgdesc='Bootstrap installer for the My Perfect ZSH configuration'
arch=('any')
url='https://github.com/GFardad/my-perfect-zsh'
license=('MIT')
depends=('bash' 'git' 'zsh')
source=("my-perfect-zsh" "LICENSE")
sha256sums=('ee26b46cf18ebc5d0c53b18eded70c632e02cd00d8aced65c4e6d4b59aa574cf' '2b7169f1b8f4b6755ac94cc2c8379fb00501e6ed320c2433e43d0f1cf340901d')

package() {
  install -Dm755 "$srcdir/my-perfect-zsh" "$pkgdir/usr/bin/my-perfect-zsh"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
