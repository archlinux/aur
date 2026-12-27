# Maintainer: Fardad Hamvar <fardad.hamvar.dev@gmail.com>
pkgname=my-perfect-zsh
pkgver=0.1.38
pkgrel=1
pkgdesc='Fast, private, reversible Zsh configuration installer'
arch=('any')
url='https://gfardad.github.io/my-perfect-zsh/'
license=('MIT')
depends=('bash' 'git' 'zsh')
optdepends=('atuin: fuzzy shell history' 'zoxide: smarter directory navigation' 'fzf: fuzzy finder')
source=("my-perfect-zsh" "LICENSE")
sha256sums=('945288a6e3970ff1cadff03806e502b6bad57a702a77cb4d1e9284917b71990c' '2b7169f1b8f4b6755ac94cc2c8379fb00501e6ed320c2433e43d0f1cf340901d')

package() {
  install -Dm755 "$srcdir/my-perfect-zsh" "$pkgdir/usr/bin/my-perfect-zsh"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
