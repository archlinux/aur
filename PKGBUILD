# Maintainer: GFardad <GFardad@users.noreply.github.com>
pkgname=my-perfect-zsh
pkgver=0.1.23
pkgrel=1
pkgdesc='Bootstrap installer for the My Perfect ZSH configuration'
arch=('any')
url='https://github.com/GFardad/my-perfect-zsh'
license=('MIT')
depends=('bash' 'git' 'zsh')
source=("my-perfect-zsh" "LICENSE")
sha256sums=('31f0d7df8f585f36825faa06b4c1fb091a2d633f5209dbe7846a040c9f3cd0d4' '2b7169f1b8f4b6755ac94cc2c8379fb00501e6ed320c2433e43d0f1cf340901d')

package() {
  install -Dm755 "$srcdir/my-perfect-zsh" "$pkgdir/usr/bin/my-perfect-zsh"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
