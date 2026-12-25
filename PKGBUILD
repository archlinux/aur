# Maintainer: GFardad <GFardad@users.noreply.github.com>
pkgname=my-perfect-zsh
pkgver=0.1.24
pkgrel=1
pkgdesc='Bootstrap installer for the My Perfect ZSH configuration'
arch=('any')
url='https://github.com/GFardad/my-perfect-zsh'
license=('MIT')
depends=('bash' 'git' 'zsh')
source=("my-perfect-zsh" "LICENSE")
sha256sums=('9c0493080b578c1104d22d2a118dde095a55d119eab8879f7e3f7defc4d9f9f1' '2b7169f1b8f4b6755ac94cc2c8379fb00501e6ed320c2433e43d0f1cf340901d')

package() {
  install -Dm755 "$srcdir/my-perfect-zsh" "$pkgdir/usr/bin/my-perfect-zsh"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
