# Maintainer: Fardad Hamvar <fardad.hamvar.dev@gmail.com>
pkgname=my-perfect-zsh
pkgver=0.1.39
pkgrel=1
pkgdesc='Fast, private, reversible Zsh configuration installer'
arch=('any')
url='https://gfardad.github.io/my-perfect-zsh/'
license=('MIT')
depends=('bash' 'git' 'zsh')
optdepends=('atuin: fuzzy shell history' 'zoxide: smarter directory navigation' 'fzf: fuzzy finder')
source=("my-perfect-zsh" "LICENSE")
sha256sums=('c7f5e3a18e756b3d9f34f63726a5d50eae332c1fa4bbbb409190cfd1ebfca168' '2b7169f1b8f4b6755ac94cc2c8379fb00501e6ed320c2433e43d0f1cf340901d')

package() {
  install -Dm755 "$srcdir/my-perfect-zsh" "$pkgdir/usr/bin/my-perfect-zsh"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
