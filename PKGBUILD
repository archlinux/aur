# Maintainer: Fardad Hamvar <fardad.hamvar.dev@gmail.com>
pkgname=my-perfect-zsh
pkgver=0.1.33
pkgrel=1
pkgdesc='Fast, private, reversible Zsh configuration installer'
arch=('any')
url='https://gfardad.github.io/my-perfect-zsh/'
license=('MIT')
depends=('bash' 'git' 'zsh')
optdepends=('atuin: fuzzy shell history' 'zoxide: smarter directory navigation' 'fzf: fuzzy finder')
source=("my-perfect-zsh" "LICENSE")
sha256sums=('5a0be3b28e1e9d547c86dcec53bf27d6683a41f5c4d8280cb4caf1e016a17a40' '2b7169f1b8f4b6755ac94cc2c8379fb00501e6ed320c2433e43d0f1cf340901d')

package() {
  install -Dm755 "$srcdir/my-perfect-zsh" "$pkgdir/usr/bin/my-perfect-zsh"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
